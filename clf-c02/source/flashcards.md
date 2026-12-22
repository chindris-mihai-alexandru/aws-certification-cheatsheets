# CLF-C02 Flashcards

**1. A company needs a cost-effective, predictable compute solution for a 24/7 application. Which AWS EC2 pricing model should they use?**

Savings Plans for constant, predictable, always-on usage; they offer cost savings and are not interruptible. On-Demand is for short runs, Spot is for interruptible work, and Reserved Instances are for long-term commitments.

**2. A company needs to run a short, temporary job that can be interrupted. Which EC2 pricing model is best?**

Spot Instances for interruptible, stateless work; they are cost-effective but can be interrupted at any time. On-Demand and Reserved Instances are not interruptible.

**3. A user wants to run a 7-hour job with no interruption risk. Which EC2 pricing model should they use?**

On-Demand Instances for short, uninterrupted runs; they offer flexibility without interruption. Spot Instances and Reserved Instances are not suitable for short, fixed-duration jobs with no interruption risk.

**4. A company wants to reduce costs with a steady, long-term workload. What EC2 pricing model should they use?**

Reserved Instances for long-term, predictable workloads; they provide significant cost savings. Savings Plans are for consistent usage, not just long-term.

**5. A user wants to deploy a web application using AWS Elastic Beanstalk. What does Elastic Beanstalk manage for them?**

Elastic Beanstalk manages infrastructure provisioning, scaling, and application deployment; users only need to upload their application code. It does not manage the underlying OS or network configuration.

**6. A company needs to run a self-managed relational database on EC2. When is this preferable to managed services like Amazon RDS?**

When the company requires full control over the database engine, patching, and configuration; managed services like Amazon RDS provide automated patching and maintenance.

**7. A company needs to run a cache for high-performance applications. Which service is best suited?**

Amazon ElastiCache for high-performance caching; it is managed and optimized for low-latency access. DynamoDB is for NoSQL workloads, not caching.

**8. A user needs to securely connect individual laptops to AWS. Which solution should they use?**

Client VPN for individual devices; it allows users to connect securely from their laptops. Site-to-Site VPN connects entire networks, not individual devices.

**9. A company wants to connect two on-premises networks together securely. Which solution should they use?**

Site-to-Site VPN for connecting entire networks; it establishes a secure tunnel between two networks. Client VPN is for individual users or devices.

**10. A company is considering AWS Direct Connect. Is it encrypted by default?**

No, AWS Direct Connect is private but not encrypted; a VPN is encrypted. Direct Connect provides dedicated connectivity without encryption, while a VPN encrypts traffic.

**11. A company wants to ensure AWS CloudTrail logs are encrypted. Which service should they use?**

AWS KMS for encryption of CloudTrail logs; it provides key management for encryption. Using a non-KMS service would not ensure proper encryption of logs.

**12. A company wants to manage costs across multiple AWS accounts. What should they use?**

AWS Organizations with consolidated billing for cost isolation; it enables centralized billing and cost allocation. SCPs provide access control, not cost management.

**13. A company wants to restrict access to certain AWS services across all accounts. What should they use?**

Service Control Policies (SCPs) in AWS Organizations to enforce access restrictions; they control permissions at the organizational level. Consolidated billing only manages cost sharing.

**14. A company wants to prevent unauthorized access to AWS resources. What is the primary responsibility of the customer in the shared responsibility model?**

The customer is responsible for securing the operating system, configuring firewalls, and managing IAM permissions; AWS manages the underlying infrastructure and platform security.

**15. A company wants to migrate a database from on-premises to AWS. Which service should they use?**

AWS DMS for database migration; it supports migration of structured data between databases. MGN is for server migration, not databases.

**16. A company wants to migrate on-premises servers to AWS. Which service should they use?**

AWS Migration Hub with AWS MGN for server migration; it provides a unified view of on-premises assets and automates server migration. DMS is for data migration, not server migration.

**17. A company needs to convert a legacy database schema to a modern format. Which service should they use?**

AWS Schema Conversion Tool (SCT) for schema conversion; it converts legacy database schemas to modern formats. DMS and MGN are not for schema conversion.

**18. A user is confused between elasticity, high availability, and agility. What is the difference?**

Elasticity is the ability to scale resources up or down automatically; high availability ensures systems remain operational during failures; agility refers to the speed of deployment and response to change.

**19. A company wants to host a static website on AWS without using EC2. What service should they use?**

Amazon S3 with static website hosting; it allows hosting of static websites directly without needing EC2. S3 is not a compute service, so it is not used with EC2 for this purpose.

**20. A company is concerned about RDS security. Are RDS backups and security groups managed by AWS or the customer?**

RDS backups are AWS-managed; RDS security groups are customer-managed. This distinction is critical for understanding ownership of security and availability.