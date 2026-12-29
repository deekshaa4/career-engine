# Career Engine

An AI-assisted learning project exploring reusable, evidence-based job application workflows. The framework adapts an existing private workflow into a general-purpose public template, prepared with assistance from ChatGPT. The public version contains fictional examples only.

## What it does
- Candidate identity and output-choice gates.
- Evidence-based fit scoring, with hard eligibility failures overriding fit.
- Missing-evidence discovery before claims enter application copy.
- Human-reviewed international sponsorship, eligibility and salary research.
- CV and cover letter tailoring instructions with a final document quality gate.
- A local Python reference checker for structured, manually supplied decisions.

## Quick start
1. Download the standalone skill ZIP from this repository’s Releases page, or use the reusable [skill](skill/career-engine/SKILL.md) directly. Follow [SETUP_GUIDE.md](SETUP_GUIDE.md) to install it into your own compatible assistant account.
2. Use a fictional example first, or provide a private candidate profile and master CV in your own authorised workspace.
3. Ask for a vacancy assessment and choose the output you want.
4. Optionally run the local reference checker:
   ```sh
   python3 src/check_application.py examples/assessment.json
   python3 -m unittest discover -s tests -v
   ```

No API keys or data uploads are required for the reference checker. It does not call an LLM, browse, verify legal requirements, create documents, inspect real formatting or submit applications. The skill directs an assistant to do supported work with user approval. External integrations depend on the assistant, connected accounts and available permissions; they are not bundled API clients.

## Documentation
- [Architecture](ARCHITECTURE.md)
- [Setup](SETUP_GUIDE.md) and [User guide](USER_GUIDE.md)
- [Security and privacy](SECURITY.md)
- [Learning journey](LEARNING_JOURNEY.md)
- [Roadmap](ROADMAP.md) and [Contributing](CONTRIBUTING.md)
- [Test cases](tests/README.md)

## Project status
Initial public release candidate (0.1.0). The policy checker and sample fixtures are included; end-to-end assistant and Google Docs tests are planned, not claimed. No hiring outcomes or ATS compatibility are guaranteed.

## Acknowledgement
Project maintenance: Deeksha C M Gowda (deekshaa4). The initial implementation is an adaptation of an existing private workflow, prepared with ChatGPT assistance. The maintainer reviews, tests and extends it as a hands-on learning project; this is not a claim of unaided authorship. See the learning journey for practical exercises.

MIT licence; see [LICENSE](LICENSE).
