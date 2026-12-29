# Contributing and learning

The maintainer reviews all changes and may use ChatGPT or other assistants with transparent acknowledgement. Contributions should include a clear problem, rationale, tests or reproduction steps, and limitations. Start with fictional data; never attach real CVs, private identifiers or employer-confidential records.

## Review before committing
- Read the changed instructions and code; be able to explain them.
- Run python3 -m unittest discover -s tests -v.
- Test the fixture and review staged changes for privacy.
- For changes to the skill, run synthetic assistant scenarios and record exact expected versus observed behaviour.
- Do not claim live integrations, model accuracy, hiring outcomes or actual document validation unless demonstrated.
- For changes requiring provider access, ask for authorisation and use only necessary scopes.

## Release
Update CHANGELOG.md, assemble the standalone skill ZIP containing career-engine/SKILL.md and LICENSE, test the ZIP, tag the reviewed commit, and attach the ZIP as a release asset. The release ZIP is deliberately separate from the entire source tree. See SETUP_GUIDE.md for user installation. Never commit candidates' local private records.
