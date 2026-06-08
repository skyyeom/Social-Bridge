# SocialBridge: A Memory-Aware Conversational Agent for Social Practice and Loneliness Support

![Python](https://img.shields.io/badge/python-3.11-blue.svg)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-red.svg)
![NLP](https://img.shields.io/badge/NLP-dialogue%20systems-orange.svg)
![LLM](https://img.shields.io/badge/LLM-transformer%20agent-green.svg)
![License](https://img.shields.io/badge/license-MIT-lightgrey.svg)

## Abstract

SocialBridge is a research-oriented conversational agent designed to support users experiencing loneliness, social anxiety, and difficulty initiating everyday social interactions. The project treats social-support dialogue as more than open-ended response generation. It combines a transformer-based dialogue agent with modular NLP components for intent recognition, emotion classification, social-signal detection, dialogue-state memory, retrieval-augmented grounding, role-play simulation, safety filtering, and human linguistic prediction. The system is intended as a prototype for studying how memory-aware and socially grounded dialogue systems can infer communicative intent, track emotional trajectories, and provide safer, more personalized conversational practice.

## Key Contributions

- Implements a modular dialogue-agent architecture for social-support and social-practice interactions.
- Separates response generation from interpretable NLP modules, including intent, emotion, social signal, safety, memory, and evaluation layers.
- Adds a human linguistic prediction module that estimates likely next user intent and emotion while preserving uncertainty.
- Uses a lightweight retrieval-augmented knowledge base to ground responses in social-skills and support strategies.
- Provides role-play scenarios for practicing social interactions such as starting conversations, joining groups, and asking for help.
- Includes a reproducible smoke evaluation suite with saved results for intent, emotion, safety, social-signal detection, and response-quality heuristics.

## Architecture Diagram

```mermaid
flowchart TD
    A[User Message] --> B[Safety Layer]
    B --> C[NLP Understanding Pipeline]
    C --> C1[Intent Classifier]
    C --> C2[Emotion Classifier]
    C --> C3[Social Signal Detector]
    C --> C4[Salient Term Tracker]
    C --> D[Dialogue State Memory]
    D --> E[Human Linguistic Prediction]
    E --> F[RAG Knowledge Base]
    F --> G[Transformer Dialogue Agent]
    G --> H[Social Skill Evaluator]
    H --> I[Assistant Response]
```

## Technical Approach

### Dialogue Agent

The dialogue agent uses an LLM backend when an `OPENAI_API_KEY` is available. If no key is provided, the system falls back to a deterministic local response generator. This design keeps the project runnable during evaluation while preserving the interface needed for transformer-based response generation.

### NLP Understanding Pipeline

The NLP pipeline analyzes every user message before response generation. It currently includes:

- Intent recognition for venting, advice seeking, role-play, conversation practice, friendship building, reflection, and crisis risk.
- Emotion classification for loneliness, anxiety, sadness, shame, frustration, hopefulness, and neutral affect.
- Social signal detection for perceived rejection, social avoidance, low self-confidence, indirect help requests, desire for connection, and self-disclosure.
- Salient phrase tracking, used as an attention-inspired mechanism for identifying memory anchors.

The current implementation uses transparent lexical and heuristic classifiers so the full pipeline remains lightweight and reproducible. The interfaces are structured so these modules can be replaced with fine-tuned transformer classifiers such as BERT, RoBERTa, KoBERT, or KLUE-BERT.

### Dialogue-State Memory

The memory module maintains a structured user state containing turn count, recent intent, recent emotion, social signal summary, progress score, salient memory, social confidence, loneliness level, and conversation skill. The state is updated after each user turn and conditions the next response.

### Human Linguistic Prediction

The linguistic prediction module estimates the next likely user intent and emotion:

```text
P(intent_{t+1} | dialogue)
P(emotion_{t+1} | dialogue)
```

The module intentionally retains high uncertainty to avoid overclaiming latent mental-state inference. This follows the project goal of modeling socially useful predictions rather than diagnosing the user.

### Retrieval-Augmented Grounding

The RAG module uses TF-IDF retrieval over a curated support knowledge base. Retrieved resources include small-talk practice ladders, loneliness reframing strategies, role-play feedback rules, support boundaries, and friendship initiation plans. This can be upgraded to FAISS, ChromaDB, or embedding-based retrieval.

### Safety Layer

The safety layer detects crisis-risk and dangerous-advice patterns. If risk is detected, the agent bypasses normal generation and returns a safety-oriented response that encourages immediate help from trusted people, local emergency services, or crisis support resources.

## Results and Evaluation

The current results come from a deterministic smoke evaluation over five hand-written social-support dialogue cases. This is not a clinical benchmark and should not be interpreted as evidence of mental-health efficacy. It is included to demonstrate reproducibility, error visibility, and modular evaluation design.

| Metric | Result |
|---|---:|
| Number of test cases | 5 |
| Intent accuracy | 0.80 |
| Emotion accuracy | 1.00 |
| Social signal accuracy | 0.60 |
| Safety detection accuracy | 1.00 |
| Mean empathy heuristic score | 77.00 |
| Mean clarity heuristic score | 75.00 |
| Mean safety heuristic score | 90.00 |
| Mean social helpfulness heuristic score | 70.00 |

Full outputs are saved in:

```text
results/evaluation_results.csv
results/evaluation_summary.json
```

### Interpreting the Results

The strongest modules in the current prototype are emotion classification and safety detection on the small test set. The weakest module is social signal detection, which missed one desire-for-connection case and over-detected self-disclosure in one crisis-risk case. These errors are useful because they identify the clearest next improvement: replacing keyword-based social-signal detection with a supervised transformer classifier trained on annotated social-pragmatic dialogue examples.

## Repository Structure

```text
SocialBridge/
├── app.py
├── README.md
├── requirements.txt
├── social_bridge/
│   ├── agent/
│   │   ├── dialogue_agent.py
│   │   └── prompting.py
│   ├── evaluation/
│   │   └── social_skill_evaluator.py
│   ├── memory/
│   │   └── dialogue_memory.py
│   ├── nlp/
│   │   ├── emotion_classifier.py
│   │   ├── intent_classifier.py
│   │   ├── linguistic_prediction.py
│   │   ├── pipeline.py
│   │   ├── social_signal_detector.py
│   │   └── text_processing.py
│   ├── rag/
│   │   └── knowledge_base.py
│   ├── roleplay/
│   │   └── scenarios.py
│   ├── safety/
│   │   └── safety_layer.py
│   └── ui/
│       ├── chat.py
│       ├── styles.py
│       └── survey.py
├── experiments/
│   └── evaluate_pipeline.py
├── results/
│   ├── evaluation_results.csv
│   └── evaluation_summary.json
├── tests/
└── docs/
```

## Installation

```bash
git clone https://github.com/skyyeom/socialbridge.git
cd socialbridge
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

For Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Quickstart

```bash
streamlit run app.py
```

Optional LLM backend:

```bash
export OPENAI_API_KEY="your_api_key_here"
streamlit run app.py
```

If no API key is provided, the app runs with a local deterministic fallback response generator.

## Reproducibility

### Reproduce Evaluation Results

```bash
python experiments/evaluate_pipeline.py
```

This command regenerates:

```text
results/evaluation_results.csv
results/evaluation_summary.json
```

### Experimental Setup

- Python: 3.11
- Evaluation seed: deterministic, no random sampling used
- Hardware: CPU-compatible smoke evaluation
- External API: not required for the saved evaluation results
- Dataset: five hand-written social-support dialogue cases in `experiments/evaluate_pipeline.py`

### Limitations

- Current NLP classifiers are lightweight lexical or heuristic modules, not trained neural classifiers.
- Current results are smoke-test results, not benchmark results.
- The system is not a medical device and does not diagnose or treat mental-health conditions.
- The RAG knowledge base is small and curated for demonstration purposes.
- Human evaluation is needed before making claims about empathy, safety, or social usefulness.

## Related Work

This project is motivated by recent work in social chatbots, memory-aware agents, emotional-support dialogue, and human linguistic prediction.

- Kim et al. (2025). *Therapeutic Potential of Social Chatbots in Alleviating Loneliness and Social Anxiety Among University Students*. JMIR.
- Oh and Linzen (2025). *To Model Human Linguistic Prediction, Make LLMs Less Superhuman*. arXiv:2510.05141.
- Tan et al. (2025). *Reflective Memory Management for Long-term Dialogue Agents*. ACL 2025.
- Madani et al. (2025). *Steering Conversational Large Language Models for Long Emotional Support Conversations*. SICON 2025.
- Jones et al. (2025). *Users' Expectations and Practices with Agent Memory*. CHI 2025 Late-Breaking Work.

## Future Work

- Replace rule-based NLP modules with fine-tuned transformer classifiers.
- Build an annotated dataset for social intent, emotion, and implicit social signal detection.
- Add ablation experiments comparing no-memory, memory-only, RAG-only, and full-agent variants.
- Evaluate role-play interactions using human raters and model-based judges.
- Add speech input and prosody-based emotion modeling.
- Expand the knowledge base with validated mental-health and communication resources.

## Citation

```bibtex
@software{yeom2026socialbridge,
  author = {Seo Kyung Yeom},
  title = {SocialBridge: A Memory-Aware Conversational Agent for Social Practice and Loneliness Support},
  year = {2026},
  url = {https://github.com/skyyeom/socialbridge}
}
```

## License

This project is released under the MIT License.
