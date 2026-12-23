# AIF-C01 Revision: Weights and Traps

_Host, Guest_

**Host:** We are starting the revision with the heaviest domain, Applications of Foundation Models. It carries a twenty-eight percent weight on the exam.

**Guest:** That is a significant chunk. What exactly does that domain focus on?

**Host:** It focuses on selecting foundation models based on the specific use case, such as text, image, or audio.

**Guest:** So it is about matching the model to the task. Are there other critical components?

**Host:** Knowledge bases are critical. They enable models to retrieve information directly from internal company data.

**Guest:** That sounds like the RAG concept. What about agents in this context?

**Host:** Agents are defined as systems that automate workflows by combining model outputs with specific actions.

**Guest:** And how do we keep those automated actions safe? I am seeing guardrails mentioned.

**Host:** Guardrails are built-in rules used to enforce safety, compliance, and ethical behavior in these applications.

**Host:** Let's move to the 24 percent Generative AI domain. The biggest trap there is mixing up RAG and fine-tuning.

**Guest:** Right, they sound similar but the mechanisms are different. How do we distinguish them?

**Host:** RAG is retrieval-augmented. It fetches relevant information from external sources before the model generates a response.

**Guest:** So it's pulling data in at query time. Fine-tuning is different, isn't it?

**Host:** Exactly. Fine-tuning adapts the pre-trained model itself using custom data. It changes the model, not just the input.

**Guest:** That makes sense. Now for the 20 percent Fundamentals of AI and ML domain, there is a specific pair of terms that trips people up.

**Host:** Tokens versus embeddings. I always mix those up in my head.

**Guest:** Tokens are the smallest unit of text input, like a word or subword. Embeddings are numerical vectors.

**Host:** And embeddings represent meaning so the model can perform similarity comparisons.

**Guest:** Correct. One is the raw input chunk, the other is the mathematical representation of its meaning.

**Host:** Shifting to the security and responsible AI domains, which are 14 percent combined. Do not confuse guardrails with encryption.

**Guest:** That is a common exam trap. Why is that distinction important?

**Host:** Guardrails are behavioral. They are built-in rules that enforce safety and ethical behavior.

**Guest:** Whereas encryption is strictly about data protection.

**Host:** Yes. Encryption protects data at rest using AWS KMS and in transit using TLS. It is a security control, not a behavioral one.

**Guest:** Finally, we need to remember the shared responsibility model. It is often overlooked.

**Host:** AWS secures the cloud infrastructure. But you are responsible for securing your data, identities, prompts, and application configuration.

**Guest:** So if a prompt injection happens, that is on the customer's side to prevent with validation and guardrails.

**Host:** Precisely. AWS handles the platform, you handle the application-level security and compliance.
