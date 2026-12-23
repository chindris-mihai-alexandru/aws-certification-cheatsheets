# CLF-C02 Revision: Drilling the Weak Topics

_Host, Guest_

**Host:** Let’s look at your latest Skill Builder assessment. You scored 57 out of 65 questions, which is an 87% pass rate.

**Guest:** It’s a strong score, but I still feel the gaps in specific areas need to be closed.

**Host:** Exactly. We’ll structure the revision around the CLF-C02 exam weights to ensure efficiency.

**Guest:** That means Domain 3, Cloud Technology and Services, gets the most attention at 34% of the exam.

**Host:** Correct. It’s followed by Security at 30%, Cloud Concepts at 24%, and Billing at 12%.

**Guest:** So we start with the biggest domain to tackle my weak topics first.

**Host:** Yes, we’ll focus on your identified weak spots within Technology before moving to the other domains.

**Host:** Let's start with EC2 pricing. Your notes say Savings Plans are for constant, predictable, always-on usage.

**Guest:** Right. But if the work is interruptible and stateless, we use Spot Instances.

**Host:** And for a short, uninterrupted run, say seven hours, On-Demand is the choice.

**Guest:** Correct. For a steady base with spiky peaks, we combine Reserved Instances with a Spot Fleet.

**Host:** Now, migration services. DMS is for database migration, right?

**Guest:** Yes. MGN is for server migration, and SCT handles schema conversion.

**Host:** Keep those distinct. DMS for the database, MGN for the server, SCT for the schema.

**Guest:** Networking is where I get mixed up. Client VPN is for individual laptops or devices.

**Host:** And Site-to-Site VPN is for connecting entire networks.

**Guest:** Direct Connect is private but not encrypted. A VPN is encrypted. I need to know which question asks for which.

**Host:** Exactly. If the question asks for encryption, it's VPN. If it asks for private connectivity, it could be Direct Connect.

**Guest:** Also, S3 static website hosting works without EC2. Is that correct?

**Host:** Yes. You don't need EC2 to host a static site on S3.

**Guest:** And AWS Marketplace? I thought it was for everything.

**Host:** No. It's strictly for buying and selling software. It is not for reselling Spot capacity or ordering Direct Connect.

**Guest:** Got it. Software only.

**Host:** Exactly. Don't confuse it with infrastructure ordering.

**Host:** Let’s tackle the Shared Responsibility Model next. It’s a huge part of Domain 2, which covers thirty percent of the exam.

**Guest:** Right. The split is specific. The customer patches the guest OS and configures firewalls, security groups, and IAM.

**Host:** And AWS handles the rest. They patch the hardware, the RDS engine, and the Lambda runtime OS.

**Guest:** That Lambda runtime OS detail is crucial. It’s not the guest OS we manage; it’s part of what AWS owns in serverless scenarios.

**Host:** Speaking of RDS, there’s a specific distinction that trips people up. Who manages the backups?

**Guest:** AWS manages RDS backups. It’s fully managed on that side.

**Host:** But the security groups? That’s the customer’s job. RDS security groups are customer-managed.

**Guest:** Exactly. If the question asks who configures the security group for an RDS instance, the answer is the customer, even though AWS handles the engine patching.

**Host:** Let’s move to encryption. What mechanism is required for CloudTrail logs?

**Guest:** KMS encryption. Key Management Service is the identified mechanism for encrypting those logs.

**Host:** Okay. And finally, let’s untangle those design principles. Elasticity, High Availability, and Agility. I see them mixed up often.

**Guest:** They are different concepts. High Availability is about uptime. Elasticity is about scaling resources up or down to match demand.

**Host:** And Agility?

**Guest:** Agility is about how quickly you can launch new services or features. They are distinct architectural goals, so don’t conflate them in your answers.

**Host:** Let’s pivot to the 12% of the exam covering billing. You scored 57 out of 65 on your last attempt. That 87% is your baseline for these final sessions.

**Guest:** It is. The gap is mostly in Domain 4 specifics. I need to nail the difference between consolidated billing and actual cost isolation.

**Host:** Exactly. AWS Organizations provides consolidated billing across separate accounts. But that is not the same as control. Control comes from SCPs, Budgets, and IAM roles.

**Guest:** Right. Organizations groups the accounts so you see one bill, but you use SCPs to restrict permissions and Budgets to alert you on spend. Those are distinct mechanisms.

**Host:** And what tools do you use to analyze that spend once you have the report?

**Guest:** AWS Cost Explorer for deep dives. AWS Budgets for alerts. And Reserved Instance Reporting to see if I’m over-provisioning.

**Host:** Don’t forget the storage tiers. S3 Glacier is specifically called out as a cost-effective option for cold data.

**Guest:** Yes. Moving infrequent data to Glacier or Deep Archive is part of the cost optimization pillar mentioned in the source.

**Host:** So for the remaining study, you focus on distinguishing these tools. Organizations for structure, SCPs for limits, and Cost Explorer for visibility.

**Guest:** Precisely. If I can separate the billing structure from the security controls, I should close that gap.

**Host:** Before you go, let’s lock in the weights. Technology is thirty-four percent, Security is thirty, Concepts twenty-four, and Billing only twelve.

**Guest:** Right. I’ll drill the specific examples first. Like that seven-hour On-Demand run versus the constant Savings Plans.

**Host:** Exactly. And remember the migration distinctions: DMS for databases, MGN for servers, SCT for schema conversion.

**Guest:** Got it. I need to stop generalizing and focus on those specific names and figures from the sources.

**Host:** That’s the key. Use the precise terms, not broad concepts. Good luck.
