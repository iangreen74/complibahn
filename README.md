# complibahn

**Autonomous Compliance Officer** — AI agents that monitor regulations, assess risk, and generate policies.

A multi-agent autonomous compliance system. 6 specialized AI agents that continuously monitor regulatory changes, assess organizational risk, generate policies, and prepare audit materials. Built on the [bahn](https://github.com/iangreen74/bahn) autonomous organization engine.

## Agents

| Agent | Role | Schedule |
|---|---|---|
| Regulatory Scanner | Monitors Federal Register, state regulators, industry bodies for changes | Every cycle |
| Impact Assessor | Evaluates which regulatory changes affect the client's operations | Every cycle |
| Policy Drafter | Generates and updates internal compliance policies and procedures | Every cycle |
| Audit Preparer | Compiles documentation, evidence, and reports for regulatory audits | Every cycle |
| Training Generator | Creates compliance training materials and quizzes for staff | Every cycle |
| Risk Assessor | Continuously scores compliance posture, tracks risk trends | Every cycle |

## Supported Verticals

- **Healthcare** — HIPAA, HITECH
- **Fintech** — SOC2, PCI-DSS, GLBA
- **Food Service** — FDA, FSMA
- **Cannabis** — State-specific regulations
- **General** — GDPR, CCPA, ADA

## Pipeline

```
Regulatory Scanner → Impact Assessor → Policy Drafter → Audit Preparer → Training Generator → Risk Assessor
        ↑                                                                                          |
        └──────────────────────────── Compliance Feedback Loop ─────────────────────────────────┘
```

## Quick Start

```bash
pip install -e ".[dev]"
cp .env.example .env
python3 -m complibahn
```

## Part of the -bahn Family

Built on [bahn](https://github.com/iangreen74/bahn) | [ortobahn](https://github.com/iangreen74/ortobahn) | [rankbahn](https://github.com/iangreen74/rankbahn) | [pressbahn](https://github.com/iangreen74/pressbahn) | [hirebahn](https://github.com/iangreen74/hirebahn) | [ledgerbahn](https://github.com/iangreen74/ledgerbahn) | [lexbahn](https://github.com/iangreen74/lexbahn)

## License

MIT
