# AIF-C01 Study Flashcards

**1. What is the definition of a Foundation Model in the context of the AIF-C01 exam?**

A large-scale pre-trained model that can be adapted for various tasks. It is distinct from a standard ML model because of its scale and adaptability.

**2. How does Retrieval-Augmented Generation (RAG) differ from fine-tuning a model?**

RAG fetches relevant information from external sources before generating responses, while fine-tuning adapts a pre-trained model to a specific task using custom data. RAG retrieves; fine-tuning modifies weights.

**3. What is the difference between a token and an embedding?**

A token is the smallest unit of text input (a word or subword), while an embedding is a numerical vector representing the meaning of that word or phrase. Tokens are discrete inputs; embeddings are semantic vectors.

**4. How do model guardrails differ from data encryption?**

Guardrails are built-in rules that enforce safety, compliance, and ethical behavior, whereas encryption protects data at rest (KMS) or in transit (TLS). Guardrails control model behavior; encryption protects data.

**5. Which AWS service is a fully managed service providing access to Foundation models via a single API without infrastructure management?**

Amazon Bedrock. It is distinct from SageMaker JumpStart, which offers pre-built templates for rapid deployment with minimal coding.

**6. What is the primary function of Amazon Comprehend?**

It analyzes text for sentiment, entities, and topics. This distinguishes it from Amazon Translate, which translates text between languages, or Transcribe, which converts audio to text.

**7. In the context of Responsible AI, how is 'Bias' defined?**

Bias refers to unfair or skewed outcomes due to training data or model design. This is distinct from variance, which relates to model complexity and overfitting, though bias is the specific term for skewed outcomes.

**8. What is the 'Shared Responsibility Model' for AI security?**

AWS secures the cloud, while you secure your data, identities, prompts, and application configuration. Users must manage application-level security, such as IAM roles and data access.

**9. How is 'Prompt injection' defined and how should it be mitigated?**

It is malicious input that tries to override model instructions. Mitigation includes validating input, limiting tool access, and using guardrails. It is distinct from simple data leakage.

**10. What is the purpose of SageMaker Model Cards?**

They are standardized records of a model's intended use, performance, and limitations. They support transparency and explainability, distinct from data lineage which tracks data flow.

**11. Which AWS service detects and classifies sensitive data, such as PII, in Amazon S3?**

Amazon Macie. It is distinct from AWS KMS, which provides encryption for data at rest, and IAM, which controls access permissions.

**12. What is 'Data lineage' in the context of AI governance?**

It tracks data from its source through every transformation so model inputs can be audited and reproduced. This ensures traceability and compliance, distinct from model cards which describe the model itself.