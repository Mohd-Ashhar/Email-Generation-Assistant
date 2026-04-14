# Email Generation Assistant — Final Report

## 1. Prompt Template

### System Instruction (Role-Playing)

The model is assigned the role of an executive communications specialist:

> You are an executive communications specialist with 15 years of experience drafting corporate correspondence for Fortune 500 executives. You craft emails that are precise, professional, and perfectly calibrated to the requested tone.
>
> Rules:
> - Include ALL key facts provided — never omit requested information.
> - Match the requested tone exactly (formal, casual, urgent, or empathetic).
> - Use a clear subject line.
> - Keep emails concise — say what needs to be said, nothing more.
> - Do not use placeholder names or brackets — write a complete, ready-to-send email.
> - Use "Best regards" or an appropriate sign-off matching the tone.
> - Output ONLY the email (Subject line + Body). No commentary or explanation.

### Few-Shot Examples

The user prompt includes 3 demonstration examples before the actual request:

1. **Formal example**: Budget approval request — demonstrates professional structure and formal salutations.
2. **Casual example**: Project update to the team — demonstrates friendly tone, contractions, and informal sign-off.
3. **Urgent example**: Critical server alert — demonstrates urgency markers, action-oriented language, and brevity.

After the examples, the actual request follows with labeled Intent, Key Facts, and Tone.

### Rationale

Combining Role-Playing with Few-Shot examples provides two complementary benefits:
- **Role-Playing** constrains the model's persona to produce consistently professional output.
- **Few-Shot** demonstrates concrete formatting, length, and style expectations that pure instructions cannot convey as effectively.

---

## 2. Custom Metric Definitions and Logic

### Metric 1: Fact Recall (0.0–1.0)

**Definition**: The proportion of user-provided key facts that are semantically incorporated into the generated email.

**Logic**: For each key fact in the input, an LLM judge (GPT-4o-mini) is asked: "Does this email incorporate the following fact?" with a YES/NO response. The score is `recalled_facts / total_facts`.

**Why this metric**: An email generation assistant that drops requested information is fundamentally broken. Fact recall is the most critical quality signal — it measures whether the tool does its primary job.

### Metric 2: Tone Accuracy (0.0–1.0)

**Definition**: How accurately the generated email matches the user's requested tone (formal, casual, urgent, or empathetic).

**Logic**: A hybrid of two sub-scores:
- **Heuristic score (30% weight)**: Python regex checks for tone-specific linguistic markers (e.g., "Dear" and "Best regards" for formal; "Hey" and "!" for casual; "URGENT" and "immediately" for urgent; "understand" and "apologize" for empathetic).
- **LLM judge score (70% weight)**: GPT-4o-mini classifies the email's tone as one of the four categories. Score is 1.0 if it matches the target, 0.0 otherwise.

**Why this metric**: Tone mismatch makes emails unusable in professional settings. A casual response to a formal request, or a mild response to an urgent situation, can cause real-world harm.

### Metric 3: Conciseness (0.0–1.0)

**Definition**: Whether the generated email is appropriately sized relative to the human reference email.

**Logic**: Pure Python computation:
1. **Length score**: `1.0 - |generated_words - reference_words| / reference_words`. Emails exceeding 2x the reference word count score 0.
2. **Filler penalty**: -0.05 for each detected filler phrase (e.g., "I hope this email finds you well", "please do not hesitate to").
3. **Final score**: `max(0.0, length_score - filler_penalty)`.

**Why this metric**: AI-generated emails are notoriously verbose. Conciseness ensures the assistant produces emails that busy professionals would actually send, not bloated text that needs heavy editing.

---

## 3. Evaluation Data

Raw evaluation data is available in:
- `output/evaluation_report.csv` — tabular scores for all 10 scenarios
- `output/evaluation_report.json` — full data including generated emails and metric definitions

Run `python main.py evaluate` to regenerate.

---

## 4. Comparative Analysis

### Models Compared
- **Model A**: GPT-4o-mini (`gpt-4o-mini`) — OpenAI's cost-efficient model
- **Model B**: GPT-4o (`gpt-4o`) — OpenAI's flagship model

Both models used the identical Few-Shot + Role-Playing prompt. The only variable was the model itself.

### Results

| Metric | GPT-4o-mini | GPT-4o |
|--------|-------------|--------|
| Fact Recall | **1.0000** | **1.0000** |
| Tone Accuracy | **0.9036** | 0.8486 |
| Conciseness | 0.8522 | **0.8675** |
| **Overall** | **0.9186** | 0.9054 |

Full comparison data is in `output/comparison_report.json`. Run `python main.py compare` to regenerate.

### Analysis

**Which model performed better?**

GPT-4o-mini achieved a higher overall average of **0.9186** vs **0.9054** for GPT-4o across all 3 custom metrics and 10 scenarios. Both models achieved perfect fact recall (1.0), meaning they never dropped a requested key fact. The decisive difference was in tone accuracy, where GPT-4o-mini scored 0.9036 vs GPT-4o's 0.8486 — a meaningful 5.5-point gap. GPT-4o had a slight edge on conciseness (0.8675 vs 0.8522), but not enough to overcome its tone accuracy deficit.

**Biggest failure mode of the lower-performing model:**

GPT-4o's most significant failure was on **Scenario 7** ("Request feedback on a document") for the **tone accuracy** metric, where it scored **0.30** vs GPT-4o-mini's **1.0** — a gap of **0.70**. The LLM judge classified GPT-4o's output as formal rather than casual, despite the scenario requesting a casual tone. The generated email used phrases like "Your input is crucial" and signed off with "Best," instead of the warmer, more relaxed language expected. GPT-4o also struggled with Scenario 8 ("Notify customers of a price increase"), scoring only 0.25 on tone accuracy for an empathetic email — the same weakness GPT-4o-mini exhibited on that scenario. This suggests empathetic tone is the hardest for both models to achieve, but GPT-4o additionally struggles to downshift into casual register.

**Production recommendation:**

**GPT-4o-mini** is recommended for production use based on the following evidence:
1. **Equal fact recall (1.0)** — both models include all requested information, so no advantage to the larger model
2. **Superior tone accuracy (0.9036 vs 0.8486)** — GPT-4o-mini more reliably matches the requested tone, especially for casual emails, reducing the risk of sending tone-inappropriate correspondence
3. **Comparable conciseness (0.8522 vs 0.8675)** — the marginal conciseness advantage of GPT-4o does not justify the trade-off
4. **Cost efficiency** — GPT-4o-mini is significantly cheaper per token than GPT-4o, and delivers better results on this task, making it the clear choice for a production email generation assistant

---

*Report generated as part of the AI Engineer Candidate Assessment.*
