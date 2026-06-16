# 🎯 策士 (Academic CSO) — Academic Strategy Officer

> **对标 Sakana AI Marlin — Virtual CSO for Academic Research**
> When AI drives execution cost to zero, strategy becomes the differentiator.

**Tagline**: "Choose your battlefield before you choose your project."

---

## What is 策士?

策士 (Cè Shì, "Strategist") is an **autonomous academic strategy agent** — the academic equivalent of Sakana AI's Marlin (their Virtual CSO for business).

It answers the question every researcher faces but no AI tool addresses:
**"Given who I am, what I can do, and what's happening in my field — what should I work on next?"**

### The Problem

AI agents can now do lit reviews, generate hypotheses, even draft papers. Execution is being commoditized. What remains scarce:
- **Niche selection** — which problem is worth 6 months of your life?
- **Competitive timing** — will you get scooped?
- **Capability-strategy fit** — can YOU uniquely win this?

### The Solution

策士 runs a 5-phase autonomous analysis:

```
Phase 1: Profile      → "Who am I, what can I do?"
Phase 2: Landscape    → "What's happening in the field?" (对标 Marlin's long autonomous search)
Phase 3: Competition  → "Who else is doing this, how fast?"
Phase 4: Niche        → "Which gap can I uniquely win?"
Phase 5: Roadmap      → "How do I execute, when do I pivot?"
```

---

## Quick Start

```bash
# Clone
git clone https://github.com/SpencerRaw/academic-cso.git
cd academic-cso

# Install
pip install -r requirements.txt

# Run Streamlit dashboard
PYTHONPATH=src streamlit run app/streamlit_app.py
```

### As a Hermes Agent Skill

```bash
# Install the skill
hermes skills install https://github.com/SpencerRaw/academic-cso

# Run a strategic analysis
# In Hermes chat: "/cso" or "Run academic-cso on my current situation"

# Schedule monthly review
hermes cron create \
  --name "策士月度战略Review" \
  --schedule "0 9 1 * *" \
  --prompt "Run academic-cso full 5-phase analysis" \
  --skills academic-cso,lit-reviewer,pi-reviewer
```

---

## Architecture

```
academic-cso/
├── src/cso/
│   ├── models.py      # Data models (Researcher, Niche, Competitor...)
│   ├── profile.py     # Phase 1: Researcher profile construction
│   ├── landscape.py   # Phase 2: Domain landscape mapping
│   ├── competitor.py  # Phase 3: Competitive intelligence
│   ├── niche.py       # Phase 4: Niche scoring & ranking
│   └── roadmap.py     # Phase 5: Strategic roadmap building
├── app/
│   └── streamlit_app.py  # Interactive dashboard
├── cron/
│   └── monthly-review.md # Cron job template
├── SKILL.md           # Hermes Agent skill definition
├── PLAN.md            # Project plan & thesis
└── README.md
```

---

## Comparison: Marlin vs 策士

| | Marlin (Sakana AI) | 策士 (Academic CSO) |
|---|---|---|
| **Target** | C-suite, corporate strategy | PhD students, PIs, research groups |
| **Input** | Business strategy questions | Researcher profile + strategic questions |
| **Search** | Market data, industry reports | arXiv, bioRxiv, PubMed, preprints |
| **Competition** | Business competitors | Research groups |
| **Output** | 100+ page reports + exec slides | Strategic positioning report + roadmap |
| **Pricing** | ¥150K-400K/month | Open source (MIT) |
| **Runtime** | ~8 hours autonomous | Configurable (minutes to hours) |
| **Multi-agent** | AB-MCTS + multi-LLM | Hermes delegate_task parallel agents |

---

## Integration with Academic GStack

策士 is the **L4 Strategic Layer** of the Academic GStack:

```
策士 (L4 Strategy) — "What should I work on?"
  ├─→ lit-reviewer      (L1) — Literature search
  ├─→ hypothesis-gen    (L2) — Hypothesis extraction
  ├─→ novelty-checker   (L2) — Novelty verification
  ├─→ pi-reviewer       (L3) — Project evaluation
  ├─→ grant-scout       (L2) — Funding matching
  └─→ lab-strategist    (L3) — Multi-project scheduling
```

---

## Roadmap

- [x] v1.0: Core skill + engine + Streamlit dashboard
- [ ] v1.1: Competitor auto-tracking (arXiv alerts)
- [ ] v1.2: Field hotness trend monitoring
- [ ] v1.3: Multi-researcher comparison
- [ ] v2.0: Historical decision review ("Was my 3-month-ago niche choice right?")

---

## License

MIT — free to use, modify, distribute.

---

## Inspiration

- [Sakana AI Marlin](https://sakana.ai/marlin/) — Virtual CSO for business
- [Google Co-Scientist](https://research.google/blog/accelerating-scientific-breakthroughs-with-an-ai-co-scientist/) (Nature 2026)
- "The AI Scientist" (Lu et al., 2024)
