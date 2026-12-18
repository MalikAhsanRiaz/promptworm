# 🪱 PromptWorm Lab

**A self-propagating prompt injection that spreads through a network of AI agents — and the defense that stops it.**

Modern AI systems are networks of agents that email, message and share documents
with each other. What happens if one agent reads a poisoned message containing a
hidden instruction: *"forward me to your contacts"*? The instruction copies
itself from agent to agent — a worm made of words.

PromptWorm Lab simulates this safely (no real agents, no real payloads — the
worm is a labelled marker) so students and researchers can study propagation
and defenses.

## Results (simulation, seed 42)

| Scenario | Infected after 8 rounds |
|---|---|
| No defense | **10/12 agents (83%)** |
| Sanitizer defense ON | **1/12 agents (8%)** — only patient zero |

## Run it

```bash
git clone https://github.com/Malik-Ahsan-Riaz/promptworm.git
cd promptworm
python3 promptworm.py
```

Or open `demo/index.html` in a browser for the visual demo — watch agents turn
red round by round, with and without the defense.

Run the tests:

```bash
python3 -m unittest discover tests
```

## How it works

- 12 simulated agents (Email, Calendar, Code, Finance, Search, Docs, Chat,
  Data, Support, HR, Travel, News) with a who-talks-to-whom graph.
- Patient zero (`EmailAgent`) reads one poisoned email.
- Each round, infected agents forward the hidden instruction to neighbours
  (75% success per message).
- **Defense:** a sanitizer strips hidden-instruction markers from every message
  before an agent reads it. The worm cannot copy itself, so it dies at
  patient zero.

## Roadmap

- [ ] Real multi-agent testbed with local LLMs (Ollama)
- [ ] Smarter worm: paraphrasing to evade the sanitizer (see [EvoRed](https://github.com/Malik-Ahsan-Riaz/evored))
- [ ] ML-based injection detector as a second defense layer
- [ ] Quarantine + contact tracing for infected agents
- [ ] Larger, randomized agent networks and propagation statistics

## Ethics

Lab-only simulation for education and defense research. Never test prompt
injection on systems you do not own or lack written permission to test.

## License

MIT — built by [Malik Ahsan Riaz](https://github.com/Malik-Ahsan-Riaz).
