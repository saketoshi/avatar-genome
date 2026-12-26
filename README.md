# Avatar Genome

Research into human-inspired personality, cognition, motivation, memory and evolution for AI agents.

**Status: planning, plus a pilot harness checked only against a mock model.** No result about any real model is claimed.

## R0 deliverables (drafts, awaiting review)

- [Literature map](docs/research/literature_map.md)
- [Human components and how we treat them](docs/research/HUMAN_COMPONENTS.md)
- [Hypotheses](docs/research/HYPOTHESES.md)
- [Experiment protocol](docs/research/EXPERIMENT_PROTOCOL.md)
- [Data and event interface draft, draft-0](docs/research/CONTRACT_DRAFT.md)
- [Design decision records](docs/adr/)
- [Preparation for the pilot experiment](experiments/pilot/README.md) (not run with a real model)
- [Fictional data for the main experiment](experiments/main/README.md)

## Research toward Avatar Chat

- [Fitting a person and their memories into 4,000 to 8,000 tokens](docs/research/COMPACT_MEMORY.md): design, data and first results

## Development approach

P0: top priority. First carry out the academic survey R0 and settle the design of the comparison experiment.

- [Research and development plan](IMPLEMENTATION_PLAN.md)
- [Long-term vision for 2040](https://github.com/saketoshi/avatar-forge/blob/main/VISION_2040.md)
- [Overall roadmap and repository responsibilities](https://github.com/saketoshi/avatar-forge/blob/main/PORTFOLIO_ROADMAP.md)

Implementers follow the plan: survey existing research and open-source software, and record the grounds for adopting or rejecting each option as an ADR. Technology choices, schedule and budget are not fixed. Only synthetic data is used in this public repository; personal conversations and secrets are never stored here.

## Language of the experiment material

The personas, scenes, events, rater notes and prompts under `experiments/`, `fixtures/`, `src/genome_lab/arms.py` and `src/genome_lab/compact.py` are in Japanese on purpose. They are the stimuli of the experiment, and the leak, length and agreement figures reported here were measured on that exact wording. Translating them would make a different experiment.

This project is part of the Agent-native Business research portfolio. Human-inspired behavior does not establish consciousness, legal personhood, or independent authorization.

## License

Original code, documentation and synthetic data: [MIT](LICENSE). Cited papers and quotations remain under their owners' terms.
