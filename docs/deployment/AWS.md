# Email Generator - Production Deployment Guide

## Table of Contents
1. [AWS Deployment Options](#aws-deployment-options)
2. [Pre-deployment Checklist](#pre-deployment-checklist)
3. [Deployment Steps](#deployment-steps)
4. [Monitoring and Maintenance](#monitoring-and-maintenance)
5. [Scaling and Optimization](#scaling-and-optimization)
6. [Cost Optimization](#cost-optimization)
7. [Troubleshooting](#troubleshooting)

---

## AWS Deployment Options

### Option 1: AWS App Runner (Recommended for Streamlit)

**Pros:**
- Fully managed service
- Auto-scaling built-in
- Simple deployment from container registry
- Easy environment configuration
- Cost-effective for low-to-medium traffic

**Cons:**
- Limited customization compared to ECS
- Less control over infrastructure

**Estimated Cost:** $5-50/month for low-traffic apps

### Option 2: ECS on Fargate (Recommended for Production)

**Pros:**
- Better control and customization
- More cost-efficient at scale
- Auto-scaling with ALB
- Better for complex setups

**Cons:**
- More configuration required
- Requires understanding of AWS networking

**Estimated Cost:** $20-100/month depending on usage

### Option 3: Lambda + API Gateway

**Pros:**
- Serverless, pay-per-invocation
- No infrastructure management
- Automatic scaling

**Cons:**
- 15-minute timeout limit
- Not ideal for Streamlit apps (need external hosting)
- Cold start issues

**Estimated Cost:** $0.50-10/month (very low traffic only)

### Option 4: EC2 with Auto Scaling

**Pros:**
- Full control
- Cost-effective for sustained high traffic
- Familiar infrastructure setup

**Cons:**
- Manual infrastructure management
- Requires DevOps expertise

**Estimated Cost:** $50-200/month

---

## Pre-deployment Checklist

### Code Preparation
- [ ] Run `validate_project.py` to ensure all modules are correct
- [ ] Update version in `main.py`
- [ ] Remove debug code and test files
- [ ] Ensure all dependencies are in `requirements.txt`
- [ ] Test with production environment variables

### AWS Account Setup
- [ ] Create AWS account with billing enabled
- [ ] Set up IAM user with appropriate permissions:
  - ECR (Elastic Container Registry)
  - ECS (Elastic Container Service) or App Runner
  - CloudWatch (Logging)
  - Secrets Manager
  - RDS (if using database)
  - S3 (for backups)

### Security Review
- [ ] Store API keys in AWS Secrets Manager
- [ ] Enable VPC security groups
- [ ] Configure SSL/TLS certificates
- [ ] Set up rate limiting
- [ ] Enable audit logging
- [ ] Review IAM policies (least privilege)

### DNS and Domain
- [ ] Register domain (or use Route 53)
- [ ] Create SSL certificate in ACM
- [ ] Set up DNS records

---

## Deployment Steps

### Step 1: Prepare ECR Repository

```bash
# Set AWS region
export AWS_REGION=us-east-1
export AWS_ACCOUNT_ID=$(aws sts get-caller-identity --query Account --output text)

# Create ECR repository
aws ecr create-repository \
  --repository-name email-generator \
  --region $AWS_REGION

# Get login token
aws ecr get-login-password --region $AWS_REGION | \
  docker login --username AWS --password-stdin \
  $AWS_ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com
```

### Step 2: Build and Push Docker Image

```bash
# Navigate to project directory
cd EmailGeneratorApp

# Build Docker image
docker build -t email-generator:latest .

# Tag image for ECR
docker tag email-generator:latest \
  $AWS_ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com/email-generator:latest

# Push to ECR
docker push $AWS_ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com/email-generator:latest
```

### Step 3A: Deploy with App Runner

```bash
# Create App Runner service
aws apprunner create-service \
  --service-name email-generator \
  --source-configuration \
    RepositoryType=ECR,\
ImageRepository.ImageIdentifier=$AWS_ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com/email-generator:latest,\
    ImageRepository.RepositoryType=ECR,\
    AutoDeploymentsEnabled=true \
  --instance-configuration \
    Cpu=1\ VCPU,\
    Memory=2\ GB,\
    InstanceRoleArn=arn:aws:iam::$AWS_ACCOUNT_ID:role/ecsTaskExecutionRole \
  --network-configuration \
    EgressConfiguration.EgressType=VPC,\
    EgressConfiguration.VpcConnectorArn=arn:aws:apprunner:$AWS_REGION:$AWS_ACCOUNT_ID:vpc-connector/app-runner-vpc \
  --tags Key=Environment,Value=production Key=Application,Value=email-generator \
  --region $AWS_REGION
```

### Step 3B: Deploy with ECS Fargate

#### Create ECS Cluster

```bash
# Create ECS cluster
aws ecs create-cluster \
  --cluster-name email-generator-cluster \
  --region $AWS_REGION

# Create log group
aws logs create-log-group \
  --log-group-name /ecs/email-generator \
  --region $AWS_REGION
```

#### Register Task Definition

```bash
# Create task-definition.json with the following content:
cat > task-definition.json << 'EOF'
{
  "family": "email-generator",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "512",
  "memory": "1024",
  "executionRoleArn": "arn:aws:iam::ACCOUNT_ID:role/ecsTaskExecutionRole",
  "taskRoleArn": "arn:aws:iam::ACCOUNT_ID:role/ecsTaskRole",
  "containerDefinitions": [
    {
      "name": "email-generator",
      "image": "ACCOUNT_ID.dkr.ecr.REGION.amazonaws.com/email-generator:latest",
      "portMappings": [
        {
          "containerPort": 8501,
          "protocol": "tcp"
        }
      ],
      "essential": true,
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/email-generator",
          "awslogs-region": "REGION",
          "awslogs-stream-prefix": "ecs"
        }
      },
      "environment": [
        {
          "name": "STREAMLIT_SERVER_HEADLESS",
          "value": "true"
        },
        {
          "name": "STREAMLIT_SERVER_PORT",
          "value": "8501"
        },
        {
          "name": "STREAMLIT_SERVER_ADDRESS",
          "value": "0.0.0.0"
        }
      ],
      "secrets": [
        {
          "name": "OPENAI_API_KEY",
          "valueFrom": "arn:aws:secretsmanager:REGION:ACCOUNT_ID:secret:email-generator/openai-api-key"
        },
        {
          "name": "COHERE_API_KEY",
          "valueFrom": "arn:aws:secretsmanager:REGION:ACCOUNT_ID:secret:email-generator/cohere-api-key"
        }
      ]
    }
  ]
}
EOF

# Replace placeholders
sed -i "s/ACCOUNT_ID/$AWS_ACCOUNT_ID/g" task-definition.json
sed -i "s/REGION/$AWS_REGION/g" task-definition.json

# Register task definition
aws ecs register-task-definition \
  --cli-input-json file://task-definition.json \
  --region $AWS_REGION
```

#### Store Secrets

```bash
# Store OpenAI API key
aws secretsmanager create-secret \
  --name email-generator/openai-api-key \
  --secret-string "sk-your-api-key-here" \
  --region $AWS_REGION

# Store Cohere API key
aws secretsmanager create-secret \
  --name email-generator/cohere-api-key \
  --secret-string "your-cohere-key-here" \
  --region $AWS_REGION
```

#### Create ALB and Target Group

```bash
# Create security group
SG_ID=$(aws ec2 create-security-group \
  --group-name email-generator-sg \
  --description "Security group for email generator" \
  --region $AWS_REGION \
  --query 'GroupId' \
  --output text)

# Allow inbound HTTP
aws ec2 authorize-security-group-ingress \
  --group-id $SG_ID \
  --protocol tcp \
  --port 80 \
  --cidr 0.0.0.0/0 \
  --region $AWS_REGION

# Allow inbound HTTPS
aws ec2 authorize-security-group-ingress \
  --group-id $SG_ID \
  --protocol tcp \
  --port 443 \
  --cidr 0.0.0.0/0 \
  --region $AWS_REGION

# Create ALB
ALB_ARN=$(aws elbv2 create-load-balancer \
  --name email-generator-alb \
  --subnets subnet-12345678 subnet-87654321 \
  --security-groups $SG_ID \
  --scheme internet-facing \
  --type application \
  --region $AWS_REGION \
  --query 'LoadBalancers[0].LoadBalancerArn' \
  --output text)

# Create target group
TG_ARN=$(aws elbv2 create-target-group \
  --name email-generator-tg \
  --protocol HTTP \
  --port 8501 \
  --vpc-id vpc-12345678 \
  --target-type ip \
  --health-check-protocol HTTP \
  --health-check-path /_stcore/health \
  --health-check-interval-seconds 30 \
  --health-check-timeout-seconds 10 \
  --healthy-threshold-count 2 \
  --unhealthy-threshold-count 3 \
  --region $AWS_REGION \
  --query 'TargetGroups[0].TargetGroupArn' \
  --output text)

# Create listener
aws elbv2 create-listener \
  --load-balancer-arn $ALB_ARN \
  --protocol HTTP \
  --port 80 \
  --default-actions Type=forward,TargetGroupArn=$TG_ARN \
  --region $AWS_REGION
```

#### Create ECS Service

```bash
# Create ECS service
aws ecs create-service \
  --cluster email-generator-cluster \
  --service-name email-generator-service \
  --task-definition email-generator:1 \
  --desired-count 2 \
  --launch-type FARGATE \
  --network-configuration "awsvpcConfiguration={subnets=[subnet-12345678,subnet-87654321],securityGroups=[$SG_ID],assignPublicIp=ENABLED}" \
  --load-balancers targetGroupArn=$TG_ARN,containerName=email-generator,containerPort=8501 \
  --region $AWS_REGION
```

#### Set Up Auto-Scaling

```bash
# Register scalable target
aws application-autoscaling register-scalable-target \
  --service-namespace ecs \
  --resource-id service/email-generator-cluster/email-generator-service \
  --scalable-dimension ecs:service:DesiredCount \
  --min-capacity 2 \
  --max-capacity 10 \
  --region $AWS_REGION

# Create scaling policy
aws application-autoscaling put-scaling-policy \
  --policy-name email-generator-scaling \
  --service-namespace ecs \
  --resource-id service/email-generator-cluster/email-generator-service \
  --scalable-dimension ecs:service:DesiredCount \
  --policy-type TargetTrackingScaling \
  --target-tracking-scaling-policy-configuration \
    TargetValue=70,\
PredefinedMetricSpecification={PredefinedMetricType=ECSServiceAverageCPUUtilization} \
  --region $AWS_REGION
```

### Step 4: Configure Custom Domain (Optional)

```bash
# Create Route 53 record
aws route53 change-resource-record-sets \
  --hosted-zone-id Z12345ABCDEF \
  --change-batch '{
    "Changes": [
      {
        "Action": "CREATE",
        "ResourceRecordSet": {
          "Name": "email-gen.example.com",
          "Type": "A",
          "AliasTarget": {
            "HostedZoneId": "Z35SXDOTRQ7X7K",
            "DNSName": "email-generator-alb-123456.us-east-1.elb.amazonaws.com",
            "EvaluateTargetHealth": false
          }
        }
      }
    ]
  }' \
  --region $AWS_REGION
```

---

## Monitoring and Maintenance

### CloudWatch Monitoring

```bash
# View logs
aws logs tail /ecs/email-generator --follow

# Create custom metric alarm
aws cloudwatch put-metric-alarm \
  --alarm-name email-generator-cpu-high \
  --alarm-description "Alert when CPU is high" \
  --metric-name CPUUtilization \
  --namespace AWS/ECS \
  --statistic Average \
  --period 300 \
  --threshold 80 \
  --comparison-operator GreaterThanThreshold \
  --evaluation-periods 2
```

### Health Checks

```bash
# Check service health
aws ecs describe-services \
  --cluster email-generator-cluster \
  --services email-generator-service \
  --region $AWS_REGION \
  --query 'services[0].{ServiceName:serviceName,Status:status,DesiredCount:desiredCount,RunningCount:runningCount}'

# Check task status
aws ecs list-tasks \
  --cluster email-generator-cluster \
  --region $AWS_REGION | \
  xargs -I {} aws ecs describe-tasks \
  --cluster email-generator-cluster \
  --tasks {} \
  --region $AWS_REGION
```

---

## Scaling and Optimization

### Database Optimization (if using RDS)

```bash
# Create RDS instance for user profiles
aws rds create-db-instance \
  --db-instance-identifier email-gen-db \
  --db-instance-class db.t3.micro \
  --engine postgres \
  --master-username admin \
  --master-user-password YourSecurePassword123 \
  --allocated-storage 20 \
  --backup-retention-period 7
```

### CloudFront CDN

```bash
# Create CloudFront distribution for static assets
aws cloudfront create-distribution \
  --distribution-config '{
    "CallerReference": "email-generator-distribution",
    "DefaultCacheBehavior": {
      "ViewerProtocolPolicy": "redirect-to-https",
      "TargetOriginId": "email-generator-alb",
      "TrustedSigners": {
        "Enabled": false,
        "Quantity": 0
      },
      "ForwardedValues": {
        "QueryString": true,
        "Cookies": {"Forward": "all"}
      },
      "MinTTL": 0
    },
    "Origins": {
      "Quantity": 1,
      "Items": [
        {
          "Id": "email-generator-alb",
          "DomainName": "email-generator-alb-123456.us-east-1.elb.amazonaws.com",
          "CustomOriginConfig": {
            "HTTPPort": 80,
            "OriginProtocolPolicy": "http-only"
          }
        }
      ]
    },
    "Enabled": true
  }'
```

---

## Cost Optimization

### Reserved Instances (15-40% savings)

```bash
# Purchase 1-year reserved instance
aws ec2 purchase-reserved-instances-offering \
  --reserved-instances-offering-id \
    12345678-1234-1234-1234-123456789012 \
  --instance-count 2
```

### S3 Storage for Backups

```bash
# Create S3 bucket for backups
aws s3 mb s3://email-generator-backups-$AWS_ACCOUNT_ID

# Set lifecycle policy
aws s3api put-bucket-lifecycle-configuration \
  --bucket email-generator-backups-$AWS_ACCOUNT_ID \
  --lifecycle-configuration '{
    "Rules": [
      {
        "Id": "DeleteOldBackups",
        "Status": "Enabled",
        "Expiration": {"Days": 30}
      }
    ]
  }'
```

### Lambda for Scheduled Tasks

```bash
# Create Lambda function for cleanup
aws lambda create-function \
  --function-name email-generator-cleanup \
  --runtime python3.11 \
  --role arn:aws:iam::$AWS_ACCOUNT_ID:role/lambda-execution-role \
  --handler index.handler \
  --zip-file fileb://function.zip
```

---

## Troubleshooting

### Common Issues

#### 1. Container fails to start

```bash
# Check ECS task logs
aws ecs describe-task-definition \
  --task-definition email-generator:1 \
  --region $AWS_REGION

# Check CloudWatch logs
aws logs get-log-events \
  --log-group-name /ecs/email-generator \
  --log-stream-name ecs/email-generator/taskid
```

#### 2. API key not found

```bash
# Verify secrets in Secrets Manager
aws secretsmanager describe-secret \
  --secret-id email-generator/openai-api-key

# Update secret if needed
aws secretsmanager update-secret \
  --secret-id email-generator/openai-api-key \
  --secret-string "sk-new-api-key"
```

#### 3. Service not responding

```bash
# Check target group health
aws elbv2 describe-target-health \
  --target-group-arn arn:aws:elasticloadbalancing:REGION:ACCOUNT_ID:targetgroup/email-generator-tg/...

# Check service events
aws ecs describe-services \
  --cluster email-generator-cluster \
  --services email-generator-service \
  --region $AWS_REGION \
  --query 'services[0].events'
```

#### 4. High CPU/Memory usage

```bash
# Increase task resources
aws ecs update-service \
  --cluster email-generator-cluster \
  --service email-generator-service \
  --task-definition email-generator:2 \
  --region $AWS_REGION
```

---

## Backup and Disaster Recovery

### Automated Backups

```bash
# Create backup vault
aws backup create-backup-vault \
  --backup-vault-name email-generator-vault

# Create backup plan
aws backup create-backup-plan \
  --backup-plan BackupPlanName=email-generator-plan,Rules='[{RuleName:DailyBackups,TargetBackupVaultName:email-generator-vault,ScheduleExpression:cron(0 5 * * ? *),StartWindowMinutes:60,CompletionWindowMinutes:120,Lifecycle:{DeleteAfterDays:30}}]'
```

---

## Production Checklist

- [ ] All environment variables configured in Secrets Manager
- [ ] CloudWatch alarms set up
- [ ] Auto-scaling policies configured
- [ ] Backups and snapshots enabled
- [ ] SSL/TLS certificates installed
- [ ] Domain name configured
- [ ] Rate limiting implemented
- [ ] Logging enabled and monitored
- [ ] IAM roles with least privilege
- [ ] Security groups properly configured
- [ ] Load balancer health checks passing
- [ ] Disaster recovery plan documented

---

## Support and Resources

- AWS Documentation: https://docs.aws.amazon.com
- Streamlit Deployment: https://docs.streamlit.io/deploy
- ECS Best Practices: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/best_practices.html
- AWS Well-Architected Framework: https://aws.amazon.com/architecture/well-architected/

---

Last Updated: 2024
