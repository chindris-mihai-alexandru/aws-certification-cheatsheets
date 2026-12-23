# CLF-C02 Drill: The 34-30-24-12 Breakdown

_Host, Guest_

**Host:** We start with Domain 3, which is 34% of the exam, and Domain 2 at 30%. That means we drill EC2 pricing first. For constant, predictable usage, you need Savings Plans.

**Guest:** Right. But if the work is interruptible and stateless, Spot Instances are the choice.

**Host:** And for short runs, like seven hours, stick with On-Demand. What about mixed loads?

**Guest:** For a steady base with spiky peaks, you combine Reserved Instances with a Spot Fleet.

**Host:** Let's shift to network security. There’s a key distinction between Client VPN and Site-to-Site VPN.

**Guest:** Client VPN is for individual laptops or devices, whereas Site-to-Site VPN connects networks.

**Host:** Don't forget Direct Connect. It is private, but it is not encrypted. VPNs are encrypted.

**Guest:** Exactly. Now for the shared responsibility model. The customer patches the guest OS, configures firewalls, security groups, and IAM.

**Host:** Meanwhile, AWS patches the hardware, the RDS engine, and the Lambda runtime OS.

**Guest:** One clarification: S3 static website hosting does not require EC2.

**Host:** And for RDS, backups are managed by AWS, but security groups remain under customer management.

**Host:** Let’s start with Domain 1, which is 24% of the exam. A common trap is confusing elasticity with high availability.

**Guest:** Right. Elasticity is about scaling resources up or down based on demand, while high availability is strictly about keeping systems running.

**Host:** Keep those distinct. Moving to migration, the tools have specific roles. Which one handles databases?

**Guest:** DMS is for database migration. MGN is for server migration, and SCT handles schema conversion.

**Host:** Got it. Domain 4 is only 12%, but billing is precise. AWS Organizations handles consolidated billing and cost isolation.

**Guest:** Correct. For control, you use SCPs, Budgets, and IAM roles. Don’t mix those functions up.

**Host:** One more detail: KMS encryption applies to CloudTrail logs. And remember what AWS Marketplace actually is.

**Guest:** It’s strictly for buying and selling software. You cannot use it to resell Spot capacity or order Direct Connect.
