# AWS Certified Cloud Practitioner (CLF-C02) Cheat Sheet

## Cloud Concepts (24%)
- **AWS Cloud Benefits**: Trade fixed expenses for variable expenses; benefit from economies of scale; stop guessing capacity; increase speed and agility; eliminate data center costs; go global in minutes.  
  *Pick when discussing cost efficiency, scalability, or operational speed.*

- **AWS Design Principles**: Operational excellence, security, reliability, performance efficiency, cost optimization, and sustainability.  
  *Pick when evaluating architectural best practices or long-term cloud strategy.*

- **Migration Benefits**: Reduce business risk, improve ESG performance, grow revenue, increase operational efficiency.  
  *Pick when discussing migration strategies or organizational benefits of moving to AWS.*

- **Cloud Economics**: Fixed vs. variable costs; automation reduces human error; managed services (e.g., RDS, ECS, EKS, DynamoDB) reduce administrative overhead.  
  *Pick when comparing on-premises vs. cloud costs or evaluating service management models.*

---

## Security and Compliance (30%)
- **Shared Responsibility Model**: AWS owns security of the cloud; customer owns security in the cloud (e.g., guest OS, firewalls, IAM).  
  *Pick when identifying who is responsible for specific security controls.*

- **Security Components**: Encrypt data in transit and at rest; use IAM, security groups, NACLs, WAF, GuardDuty, Shield, CloudTrail, and Config.  
  *Pick when discussing security tools, data protection, or access control.*

- **IAM & Access Management**: Use Principle of Least Privilege; manage users, groups, policies; enable MFA; avoid using root account; use AWS Secrets Manager for credential storage.  
  *Pick when configuring access, managing permissions, or securing identities.*

- **Compliance**: AWS offers compliance programs (e.g., HIPAA, ISO 27001); AWS Artifact provides compliance documentation.  
  *Pick when addressing regulatory requirements or governance needs.*

---

## Cloud Technology and Services (34%)
- **Compute Services**:  
  - **EC2**: Virtual servers for customizable workloads.  
    *Pick for general-purpose, flexible compute.*  
  - **ECS/EKS**: Fully managed container orchestration (ECS for simpler workloads; EKS for Kubernetes).  
    *Pick when managing containers.*  
  - **Elastic Beanstalk**: Simplifies deployment and scaling of web applications.  
    *Pick when deploying web apps with minimal configuration.*  
  - **AWS Lambda**: Event-driven, serverless compute; runs without provisioning servers.  
    *Pick for stateless, event-based tasks.*  
  - **Fargate**: Serverless compute for containers; no server management.  
    *Pick when running containers without managing clusters.*  
  - **Lightsail**: Pre-configured apps/websites; minimal setup.  
    *Pick for quick, simple launches.*

- **Database Services**:  
  - **Amazon RDS**: Fully managed relational databases (e.g., MySQL, PostgreSQL).  
    *Pick when needing a managed relational DB.*  
  - **Amazon Aurora**: High-performance, MySQL-compatible managed DB.  
    *Pick for scalable, reliable relational workloads.*  
  - **Amazon DynamoDB**: Fully managed NoSQL database.  
    *Pick for schemaless, scalable data access.*  
  - **ElastiCache / Memory DB / DAX**: In-memory caching for performance.  
    *Pick when improving database performance with caching.*

- **Network Services**:  
  - **Amazon VPC**: Isolated virtual network.  
    *Pick when building private, secure networks.*  
  - **CloudFront**: CDN to deliver content faster globally.  
    *Pick when improving website/app performance.*  
  - **Route 53**: DNS service for routing traffic.  
    *Pick when managing domain names or DNS.*  
  - **Global Accelerator**: Routes traffic via AWS global network.  
    *Pick when optimizing access for global users.*

- **Migration Tools**:  
  - **DMS**: Migrates databases to AWS-managed databases.  
    *Pick when moving data between databases.*  
  - **MGN**: Migrates on-premises servers to AWS.  
    - *Pick when migrating entire servers (not just data).*  
  - **SCT**: Converts database schemas to AWS-compatible formats.  
    *Pick when converting database structures.*

---

## Billing, Pricing, and Support (12%)
- **Pricing Models**:  
  - **On-Demand**: Short, uninterrupted runs (e.g., 7 hours).  
    *Pick for short, unpredictable workloads.*  
  - **Savings Plans**: For constant, predictable, always-on usage.  
    *Pick when running workloads continuously with known usage.*  
  - **Spot Instances**: For interruptible, stateless workloads (e.g., batch processing).  
    *Pick when cost is more important than uptime.*  
  - **Reserved Instances (RI)** + **Spot Fleet**: Use Reserved Instances as a base with Spot for peak spikes.  
    *Pick when balancing cost and handling variable demand.*

- **Cost Management**: Use AWS Budgets, Cost Explorer, and Cost Allocation Tags.  
  *Pick when tracking or managing cloud spending.*

- **Support Options**: AWS Support includes different levels (Basic, Developer, Business, Enterprise); use AWS Support for troubleshooting and guidance.  
  *Pick when evaluating support needs or incident resolution.*


- **Data Transfer Costs**: Incoming transfer is free; outgoing transfer is charged.  
  *Pick when a question is about egress charges.*

- **Storage Options**: Standard, Glacier, and Deep Archive tiers trade cost against durability and retrieval speed.  
  *Pick the tier by how rarely the data is read.*

---

## Exam Traps (Easy-to-Confuse Pairs)
- **Client VPN vs Site-to-Site VPN**:  
  - Client VPN: For individual laptops or devices (end-user access).  
  - Site-to-Site: For connecting entire networks (e.g., office to AWS VPC).  
  *Trap: Questions may ask about "laptop access" – choose Client VPN.*

- **Direct Connect vs VPN**:  
  - Direct Connect: Private connection, not encrypted.  
  - VPN: Encrypted connection.  
  *Trap: Questions may imply encryption – choose VPN if encryption is required.*

- **KMS Encryption**: Required for CloudTrail logs (to protect audit logs).  
  *Trap: If a question says "CloudTrail logs are encrypted," pick KMS.*

- **Elasticity vs High Availability**:  
  - Elasticity: Ability to scale resources up/down automatically.  
  - High Availability: Design to ensure uptime during failures (e.g., via multi-AZ).  
  *Trap: Questions may use these interchangeably – pick based on definition.*

- **Organizations Billing vs Control**:  
  - Consolidated Billing: cost isolation across accounts.  
  - SCPs, Budgets, IAM Roles: governance and access control.  
  *Trap: billing questions pick Organizations; restriction questions pick SCPs.*

- **S3 Static Website Hosting**: Can host static websites without EC2.  
  *Trap: Questions may imply EC2 is required – pick S3 only.*

- **RDS Backups & Security Groups**:  
  - AWS manages backups; customer manages RDS security groups.  
  *Trap: Questions may suggest AWS controls both – pick "AWS manages backups, customer manages security groups."*

---

## My Weak Topics (Drill Areas)
- **EC2 Pricing**:  
  - **Savings Plans**: For constant, always-on usage.  
  - **Spot Instances**: For interruptible, stateless workloads.  
  - **On-Demand**: For short, uninterrupted runs (e.g., 7 hours).  
  - **Reserved + Spot Fleet**: For steady base with spiky peaks.  
  *Drill: Match use cases to pricing model.*

- **Client VPN vs Site-to-Site VPN**:  
  - Client: Individual devices (laptops).  
  - Site-to-Site: Enterprise networks.  
  *Drill: Identify which applies to user access vs network connectivity.*

- **Direct Connect (private, unencrypted) vs VPN (encrypted)**:  
  *Drill: Know which requires encryption.*

- **KMS for CloudTrail Logs**: Required to encrypt audit logs.  
  *Drill: Recognize when logs must be encrypted.*

- **AWS Organizations**:  
  - **Consolidated Billing**: Cost isolation across accounts.  
  - **SCPs, Budgets, IAM Roles**: Enforce governance and access control.  
  *Drill: Understand how cost vs control is separated.*

- **Migration Services**:  
  - **DMS**: Database migration.  
  - **MGN**: Server migration.  
  - **SCT**: Schema conversion.  
  *Drill: Match service to migration type.*

- **Shared Responsibility**:  
  - Customer: Patches guest OS, configures firewalls, security groups, IAM.  
  - AWS: Patches hardware, RDS engine, Lambda OS.  
  *Drill: Know what each party owns.*

- **AWS Marketplace**:  
  - Buy and sell software (not for reselling Spot capacity or ordering Direct Connect).  
  *Drill: Avoid confusion with Spot or connectivity services.*
- **S3 Static Website Hosting**: Can host static websites without EC2.  
  *Drill: Questions may imply EC2 is required.*

- **RDS Backups and Security Groups**: AWS manages backups; customer manages security groups.  
  *Drill: Know which side owns each.*
