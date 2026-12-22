# CLF-C02 Flashcards

**1. A company needs a cost-effective, always-on server for a web application. Which EC2 pricing model is best?**

Savings Plans; they offer volume discounts for constant, predictable, always-on usage, reducing costs compared to On-Demand or Spot Instances.

**2. A company needs to run a batch processing job that can be interrupted. Which EC2 pricing model is best?**

Spot Instances; they are interruptible and cost significantly less than On-Demand, ideal for stateless, interruptible workloads.

**3. A company needs a server for a 7-hour event that requires uninterrupted access. Which EC2 pricing model is best?**

On-Demand Instances; they provide short, uninterrupted runs without long-term commitments or scheduling requirements.

**4. A company wants to run a steady base of servers with occasional spikes. What combination of EC2 models is recommended?**

Reserved Instances for the base load and Spot Instances for spikes; this balances cost efficiency with flexibility during peak demand.

**5. A developer wants to deploy a web app with minimal configuration. Which AWS service manages the deployment for them?**

Elastic Beanstalk; it manages infrastructure provisioning, scaling, and deployment, allowing developers to focus on application code.

**6. A company is considering running a relational database on EC2 versus using a managed service. What is a key advantage of using ElastiCache?**

ElastiCache is a managed caching service that reduces database load and improves performance; running on EC2 requires more ongoing management.

**7. A company wants to store a large amount of unstructured data with low-cost access. Which service is best?**

Amazon S3; it is designed for scalable, durable, and low-cost storage of unstructured data with high availability and durability.

**8. A company needs to host a static website without using EC2. What AWS service can they use?**

Amazon S3 static website hosting; it allows websites to be hosted directly in S3 with minimal configuration and no need for EC2.

**9. A company wants to migrate a database from on-premises to AWS. Which service is best for this?**

AWS Database Migration Service (DMS); it supports migration of databases with minimal downtime and supports various database types.

**10. A company wants to migrate a server from on-premises to AWS. Which service is best for this?**

AWS Migration Hub (MGN); it provides a centralized console to manage server migrations across AWS services.

**11. A company wants to convert a database schema to a new format. Which service is best for this?**

AWS Schema Conversion Tool (SCT); it converts database schemas from one format to another, such as from Oracle to PostgreSQL.

**12. A company needs to securely connect individual users to AWS from their laptops. Which service should they use?**

Client VPN; it allows individual users to connect securely to AWS from their devices, ideal for remote workers or mobile users.

**13. A company needs to securely connect two corporate networks together. Which service should they use?**

Site-to-Site VPN; it establishes a secure connection between two networks, enabling secure communication between on-premises and AWS.

**14. A company has a Direct Connect connection but needs encryption. Which service provides encryption?**

A VPN; Direct Connect is private but not encrypted, while a VPN provides encryption between AWS and on-premises networks.

**15. A company wants to encrypt CloudTrail logs. Which AWS service should they use?**

AWS KMS; it provides encryption keys to protect data at rest and in transit, including CloudTrail logs, ensuring data confidentiality.

**16. A company uses AWS Organizations and wants to isolate costs by department. What feature enables this?**

Consolidated billing; it allows multiple accounts to share a single bill and provides a combined view of costs across accounts.

**17. A company uses AWS Organizations and wants to enforce security policies across all accounts. What feature provides this control?**

Service Control Policies (SCPs); they define permissions and enforce policies across accounts, providing granular control over access.

**18. A company wants to manage its AWS spending with visibility and alerts. What AWS tools should they use?**

AWS Cost Explorer and AWS Budgets; they provide detailed cost analysis and budget alerts to monitor and control AWS spending.

**19. A company uses AWS and wants to ensure shared responsibility is clear. Who is responsible for patching the guest OS?**

The customer; they are responsible for patching the guest operating system, configuring firewalls, and managing security groups.

**20. A company uses AWS and wants to ensure shared responsibility is clear. Who is responsible for patching the RDS engine?**

AWS; they are responsible for patching the RDS engine and the underlying database software, not the customer.