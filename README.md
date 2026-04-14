# Email Generation Assistant

An AI-powered email generation assistant that produces professional emails based on user-specified intent, key facts, and tone. Built with OpenAI GPT models and evaluated using custom metrics.

## Setup

1. **Clone the repository** and navigate to the project directory.

2. **Create a virtual environment and install dependencies:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Configure API key:**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

   Get an API key from [OpenAI Platform](https://platform.openai.com/api-keys).

## Usage

### Generate a Single Email

```bash
python main.py generate \
  --intent "Request time off" \
  --facts "3 days off Dec 20-22" "Family event" "Tasks delegated to Sarah" \
  --tone formal
```

Options:
- `--approach`: `few_shot` (default) or `zero_shot`
- `--model`: OpenAI model ID (default: `gpt-4o-mini`)

### Run Evaluation (10 Scenarios)

```bash
python main.py evaluate
```

Generates `output/evaluation_report.csv` and `output/evaluation_report.json` with scores for all 10 scenarios across 3 custom metrics.

### Run Model Comparison

```bash
python main.py compare
```

Compares GPT-4o-mini vs GPT-4o on the same 10 scenarios and outputs `output/comparison_report.json` with analysis.

### Run Tests

```bash
pytest tests/ -v
```

## Advanced Prompting Technique: Few-Shot + Role-Playing

The assistant uses two combined techniques to maximize output quality:

1. **Role-Playing**: The system message assigns the model the role of an "executive communications specialist with 15 years of experience drafting corporate correspondence." This constrains the model to produce polished, professional output.

2. **Few-Shot Examples**: The prompt includes 3 example input/output pairs (one formal, one casual, one urgent) before the actual request. These examples demonstrate the expected format, length, and quality.

The comparison uses the same Few-Shot + Role-Playing prompt on both models, isolating model capability differences (GPT-4o-mini vs GPT-4o).

## Custom Evaluation Metrics

### 1. Fact Recall (0.0–1.0)
Measures what proportion of the input key facts are semantically present in the generated email. Uses LLM-as-a-Judge (GPT-4o-mini) to check each fact individually.

### 2. Tone Accuracy (0.0–1.0)
Measures how well the email matches the requested tone. Uses a hybrid approach:
- **30% weight**: Python heuristic checking linguistic tone markers (contractions, formal salutations, urgency words, empathetic language)
- **70% weight**: LLM judge classifying the email's tone

### 3. Conciseness (0.0–1.0)
Measures whether the email is appropriately sized compared to a human reference. Pure Python metric:
- Penalizes deviation from reference word count
- Extra penalty for detected filler phrases
- Emails exceeding 2x reference length score zero

## Project Structure

```
├── src/
│   ├── client.py       # OpenAI API wrapper
│   ├── prompts.py      # Prompt templates (Few-Shot & Zero-Shot)
│   └── generator.py    # Email generation logic
├── evaluation/
│   ├── scenarios.py    # 10 test scenarios with reference emails
│   ├── metrics.py      # 3 custom metric implementations
│   ├── evaluator.py    # Evaluation orchestration
│   └── report.py       # CSV/JSON report generation
├── comparison/
│   ├── runner.py       # Runs both models
│   └── analysis.py     # Comparative analysis
├── output/             # Generated reports (gitignored)
├── report/
│   └── final_report.md # Final deliverable report
├── tests/
│   └── test_metrics.py # Unit tests for metrics
└── main.py             # CLI entry point
```
