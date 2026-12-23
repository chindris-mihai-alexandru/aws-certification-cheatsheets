# AWS Certified AI Practitioner (AIF-C01) Cheat Sheet (recovered source)

Recovered from the published SurfSense cheatsheet page, which was exported from the original AIF-C01 artifacts before they were removed from this workspace.


## Fundamentals of AI and ML ()

- **AI**: Broad field of creating systems that perform tasks requiring human intelligence.
- **ML**: Subset of AI that uses data to learn patterns and make predictions.
- **Deep learning**: ML approach using neural networks with multiple layers to model complex patterns.
- **Generative AI**: AI that creates new content (text, images, audio) based on learned patterns.
- **Foundation model**: Large-scale pre-trained model that can be adapted for various tasks.
- **LLM**: Large Language Model that generates human-like text.
- **Token**: Smallest unit of text input processed by a model (e.g., a word or subword).
- **Embedding**: Numerical vector representing the meaning of a word or phrase.
- **Vector**: Mathematical representation of data used in models for similarity comparisons.
- **RAG**: Retrieval-Augmented Generation that fetches relevant information from external sources before generating responses.
- **Agent**: Autonomous system that can perform tasks, make decisions, and interact with environments.
- **Prompt engineering**: Technique of crafting effective input prompts to guide AI behavior.
- **Fine-tuning**: Process of adapting a pre-trained model to a specific task using custom data.
- **Inference**: Process of using a trained model to make predictions or generate output.
- **Context window**: Maximum length of input text a model can process at once.
- **Temperature**: Controls randomness in model output (higher = more diverse responses).
- **Top-p**: Limits output diversity by selecting the most probable tokens up to a cumulative probability threshold.

## Fundamentals of Generative AI ()

- **Amazon SageMaker JumpStart**: Offers pre-built templates and pre-trained models (text/image generation) for rapid deployment with minimal coding.
- **Amazon Bedrock**: Fully managed service providing access to Foundation models via a single API; no infrastructure or code management required.
- **Amazon Bedrock Playground**: Interactive environment for testing and experimenting with models.
- **Amazon Q**: AI-powered assistant that can understand and work with company data and systems.
- **Amazon Comprehend**: Analyzes text for sentiment, entities, and topics.
- **Transcribe**: Converts audio to text.
- **Translate**: Translates text between languages.
- **Lex**: Enables building conversational AI (chatbots).
- **Polly**: Synthesizes natural-sounding speech from text.
- **Rekognition**: Detects objects, faces, and text in images or videos.
- **Textract**: Extracts text from scanned documents and PDFs.
- **Kendra**: Enables search across unstructured data using AI.
- **Personalize**: Recommends content based on user behavior.
- **Forecast**: Predicts future trends from time-series data.
- **Fraud Detector**: Identifies potential fraudulent activity in real time.
- **Macie**: Detects sensitive data and classifies it for security.
- **PrivateLink**: Provides private connectivity between AWS VPCs and on-premises systems.
- **IAM**: Controls access to AWS resources using roles, policies, and permissions.
- **CloudWatch**: Monitors and logs system performance and model activity.
- **CloudTrail**: Tracks API calls and user actions for auditing and security.

## Applications of Foundation Models ()

- **Model choice**: Selecting a Foundation model based on use case (e.g., text, image, audio).
- **Playground**: Allows users to test models interactively before deployment.
- **Knowledge bases**: Enable models to retrieve information from internal company data.
- **Agents**: Automate workflows by combining model outputs with actions.
- **Guardrails**: Built-in rules to enforce safety, compliance, and ethical behavior.
- **Evaluation**: Tools to assess model performance and accuracy.
- **Custom models**: Option to fine-tune or build models using your own data (requires some code or infrastructure).

## Guidelines for Responsible AI ()

- **Bias**: Unfair or skewed outcomes due to training data or model design.
- **Fairness**: Ensuring equitable treatment across different user groups.
- **Explainability**: Ability to trace and understand how decisions are made.
- **Transparency**: Clear documentation of model purpose, limitations, and data sources.
- **Privacy**: Protecting sensitive data through masking, encryption , and access controls.
- **Security**: Using IAM, encryption , and GuardDuty to defend against threats.
- **Governance**: Policies and processes to manage AI use across the organization.
- **Model cards**: Standardized documents describing model performance, limitations, and intended use.
- **Data lineage**: Tracking data from source through transformations to ensure traceability and compliance.

## Security, Compliance, and Governance for AI Solutions ()

- **IAM**: Roles, policies, and permissions decide who can invoke models, read data, and manage endpoints. Grant least privilege.
- **Encryption**: Protect data at rest with AWS KMS and in transit with TLS.
- **Amazon Macie**: Detects and classifies sensitive data, such as PII, in Amazon S3.
- **AWS PrivateLink**: Keeps traffic to supported AWS services on the private AWS network instead of the public internet.
- **Shared responsibility model**: AWS secures the cloud; you secure your data, identities, prompts, and application configuration.
- **Prompt injection**: Malicious input that tries to override model instructions. Validate input, limit tool access, and use guardrails .
- **Data lineage**: Tracks data from its source through every transformation so model inputs can be audited and reproduced.
- **SageMaker Model Cards**: Standardized records of a model's intended use, performance, and limitations.
- **AWS Config**: Tracks resource configuration and compliance. Pair it with Amazon Inspector for vulnerability findings.
- **AWS Audit Manager**: Collects evidence for controls. AWS Artifact provides AWS compliance reports.
- **AWS Trusted Advisor**: Flags security, cost, performance, and service-limit risks against AWS best practices.
- **Generative AI Security Scoping Matrix**: Maps a use case to one of five scopes and the security controls it needs.
- **Data governance**: Define data lifecycles, logging, residency, retention, and review cadence; map them to ISO, SOC , and applicable AI regulations.

## Resources used to prep (Prep links)


## Exam traps

- Misidentifying "cross-domain performance" as accuracy alone.
- Assuming all generative AI requires coding (some services like Bedrock and JumpStart support zero-code deployment).
- Confusing model guardrails with data encryption (guardrails are behavioral; encryption is data protection).
- Overlooking the shared responsibility model (AWS manages cloud security; users manage application-level security).