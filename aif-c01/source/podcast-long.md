# AIF-C01 Revision: Drilling the Confusables

_Host, Guest_

**Host:** We are reviewing the AIF-C01 exam by walking through the five domains in strict weight order, starting with the heaviest at 28 percent.

**Guest:** That puts Fundamentals of Generative AI at 24 percent, followed by Fundamentals of AI and ML at 20 percent.

**Host:** Responsible AI and Security Compliance and Governance split the remaining 28 percent, with 14 percent each.

**Guest:** The goal is to resolve specific confusable pairs using the recovered cheat sheet to prevent common exam traps.

**Host:** Correct. The cheat sheet flags issues like assuming all generative AI requires coding, which contradicts zero-code options like Bedrock.

**Guest:** It also warns against confusing model guardrails with data encryption, since guardrails are behavioral while encryption protects data.

**Host:** Moving to the Applications of Foundation Models domain. It’s worth noting this section carries the same 28 percent weight as the first domain we discussed.

**Guest:** That’s right. The key here is distinguishing between choosing the right model and testing it. You pick a foundation model based on the specific use case, like text, image, or audio.

**Host:** And before you deploy it, you can use the Playground. The source describes it as an interactive environment for testing models.

**Guest:** Exactly. It’s a step before full deployment. Now, how does that differ from using Knowledge Bases?

**Host:** Knowledge Bases are about retrieval. They allow the model to fetch information from your internal company data to ground its responses.

**Guest:** That’s distinct from Agents. The cheat sheet defines Agents as systems that automate workflows by combining model outputs with actual actions.

**Host:** So one retrieves data, the other takes action. What if the pre-built models don’t fit the specific requirements?

**Guest:** Then you look at Custom Models. This involves fine-tuning or building models using your own data.

**Host:** The source adds a caveat there. It notes that this approach requires some code or infrastructure.

**Guest:** Which contrasts sharply with the zero-code options like Bedrock or JumpStart we mentioned earlier. But how do you know if the custom or pre-built model is actually working?

**Host:** You use Evaluation tools. Their purpose is to assess model performance and accuracy.

**Guest:** Essentially, to ensure the selected foundation model meets the specific use case requirements before you commit to it.

**Host:** Let's pivot to the fundamentals of generative AI. First up is Amazon Bedrock. How does that differ from the older approach?

**Guest:** Bedrock is a fully managed service. It gives you access to foundation models through a single API.

**Host:** And the infrastructure requirement?

**Guest:** None. There is no infrastructure or code management required on your part.

**Host:** So it’s strictly zero-code. Now, how does that contrast with SageMaker JumpStart?

**Guest:** JumpStart offers pre-built templates and pre-trained models for rapid deployment, but it still requires minimal coding.

**Host:** Minimal versus zero. That’s a distinct difference in effort level.

**Guest:** Exactly. But don’t confuse these with Amazon Q.

**Host:** Why? Is Q a model generator too?

**Guest:** No. Amazon Q is an AI-powered assistant that understands and works with your company data and systems.

**Host:** That sounds similar to Comprehend, doesn't it? Since Comprehend analyzes text.

**Guest:** Not quite. Comprehend is specific to analyzing text for sentiment and entities. Q is broader, interacting with actual systems.

**Host:** So we have assistants, analysis tools, and then the conversion tools?

**Guest:** Right. Take Transcribe and Polly. Transcribe converts audio to text.

**Host:** And Polly does the reverse?

**Guest:** Polly synthesizes natural-sounding speech from text. It illustrates the breadth of both generative and non-generative AI tools available.

**Host:** We’ve covered the tools, but let’s look under the hood. How does the machine actually learn?

**Guest:** Machine learning is a subset of AI that uses data to learn patterns and make predictions.

**Host:** So it’s not just following static rules?

**Guest:** Correct. And if you need specific answers from your internal data, you use RAG.

**Host:** Retrieval-Augmented Generation. What exactly does that do?

**Guest:** It fetches relevant information from external sources before generating responses.

**Host:** That sounds different from fine-tuning.

**Guest:** It is. Fine-tuning adapts a pre-trained model to a specific task using custom data.

**Host:** So RAG pulls in new facts on the fly, while fine-tuning bakes knowledge into the model?

**Guest:** Exactly. Now, how does the model understand words? It breaks text into tokens.

**Host:** The smallest unit of text input?

**Guest:** Yes. But it also uses embeddings, which are numerical vectors representing meaning.

**Host:** Vectors? For comparison?

**Guest:** Right. They allow for similarity comparisons between concepts.

**Host:** And what about errors? Bias is a big concern.

**Guest:** Bias refers to unfair or skewed outcomes due to training data or model design.

**Host:** Is that the same as variance?

**Guest:** Not explicitly. The source defines bias, but doesn’t give a specific definition for variance in this context.

**Host:** Speaking of real-world application, is inference always batch-processed?

**Guest:** No. Real-time inference is implied by services like Fraud Detector.

**Host:** Which identifies potential fraudulent activity in real time?

**Guest:** Correct. It monitors activity as it happens rather than waiting for a batch.

**Host:** We need to distinguish guardrails from encryption. Guardrails are behavioral rules for safety, while encryption protects data using KMS and TLS.

**Guest:** Exactly. And remember the shared responsibility model. AWS secures the cloud, but you secure your data, identities, and prompts.

**Host:** What about prompt injection? That malicious input tries to override instructions.

**Guest:** You mitigate it by validating input, limiting tool access, and using those guardrails we just discussed.

**Host:** Transparency is key too. SageMaker Model Cards document a model's intended use and limitations.

**Guest:** They support governance by ensuring we understand what the model does and doesn't do.

**Host:** Last trap: not all generative AI requires coding.

**Guest:** True. Bedrock supports zero-code deployment, so you don't need to write code to use foundation models.
