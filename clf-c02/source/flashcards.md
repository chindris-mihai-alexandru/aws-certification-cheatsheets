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

**21. Which AWS service provides a fully managed database cache and data store that can be used with DynamoDB?**

Amazon ElastiCache; it is a fully managed in-memory caching service that improves the performance of DynamoDB workloads by reducing latency and read load.

**22. What is the primary purpose of AWS Global Accelerator?**

To improve application performance by routing traffic through edge locations and providing a static IP for HTTP use cases with fast regional failover; it proxies traffic over TCP and UDP to applications in one or more Regions.

**23. Which service allows you to run containerized applications without managing the underlying infrastructure?**

AWS Fargate; it is a serverless compute engine that runs containers without requiring you to manage EC2 instances or clusters.

**24. Which AWS service is a fully managed relational database engine that provides high availability and automated backups?**

Amazon Aurora; it is a fully managed relational database that offers up to 10x the throughput of MySQL or PostgreSQL with automatic backups and failover.

**25. Which service provides a scalable, flexible container platform that allows you to run and scale containerized applications on EC2 instances?**

Amazon ECS; it manages the lifecycle of containers across a cluster of EC2 instances, allowing you to launch and manage containers without managing the underlying infrastructure.

**26. Which AWS service is a fully managed Kubernetes service that simplifies the deployment and management of containerized applications?**

Amazon EKS; it is a fully managed Kubernetes service that allows you to run containerized applications without managing the underlying Kubernetes control plane.

**27. Which service enables customers to host static websites directly in S3 without using EC2?**

Amazon S3; it supports static website hosting through S3 buckets with a configuration that enables web hosting for websites without requiring an EC2 instance.

**28. Which AWS service is used to route DNS requests and provide domain name resolution?**

Amazon Route 53; it is a global DNS service that routes traffic to endpoints such as EC2 instances, CloudFront distributions, or on-premises servers based on domain names.

**29. Which service provides a global content delivery network that caches content at edge locations to reduce latency?**

Amazon CloudFront; it is a content delivery network that delivers content to users from edge locations, reducing latency and improving performance for web and mobile applications.

**30. What is the difference between a VPC subnet and a security group?**

A subnet is a range of IP addresses within a VPC, while a security group is a virtual firewall that controls inbound and outbound traffic at the instance level; subnets define network topology, security groups define traffic rules.

**31. Which service provides a managed service for storing and retrieving data in a key-value store?**

Amazon DynamoDB; it is a fully managed NoSQL database that provides fast and predictable performance with seamless scalability for web and mobile applications.

**32. Which AWS service is a managed service for relational databases that handles the underlying database engine and storage?**

Amazon RDS; it is a managed relational database service that handles the setup, operation, and scaling of databases such as MySQL, PostgreSQL, and SQL Server.

**33. Which service provides a fully managed, in-memory data store that can be used to cache data for high-performance applications?**

Amazon ElastiCache; it is a fully managed caching service that reduces the load on databases and improves application performance by storing frequently accessed data in memory.

**34. Which service is used to manage database migrations between different database engines?**

AWS DMS (Database Migration Service); it is a service that enables migration of data between on-premises databases and AWS databases, including schema conversion and data transformation.

**35. Which AWS service allows you to manage network traffic at the edge of the AWS global infrastructure?**

AWS Global Accelerator; it routes traffic from edge locations to endpoints in one or more Regions, improving performance and enabling fast failover for applications over TCP and UDP.

**36. Which service provides a fully managed database engine that is a high-availability, scalable alternative to traditional relational databases?**

Amazon Aurora; it is a fully managed, high-availability database engine that provides up to 10x the throughput of MySQL or PostgreSQL with automatic failover and backups.

**37. Which service is used to store and retrieve large amounts of unstructured data with scalable storage tiers?**

Amazon S3; it offers scalable, durable, and secure storage with tiered access options including Standard, Infrequent Access (IA), and Glacier for cost-efficient data storage.

**38. Which AWS service provides a managed, in-memory cache for DynamoDB to reduce latency and improve performance?**

Amazon DAX; it is a fully managed, in-memory cache service that improves the performance of DynamoDB by reducing read latency and improving throughput.

**39. Which service enables real-time data streaming for analytics and machine learning workloads?**

Amazon Kinesis; it is a real-time data streaming service that allows you to capture, process, and analyze streaming data for real-time analytics and machine learning applications.

**40. Which service allows you to create event-driven architectures using event-based triggers?**

Amazon EventBridge; it is a service that enables you to connect applications and services by routing events to other services, such as SNS or SQS, based on predefined rules or patterns.

