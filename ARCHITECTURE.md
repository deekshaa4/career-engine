# Architecture

Two layers, intentionally separate:

1. **Assistant workflow**: a portable Markdown skill orchestrates consent, evidence, research, drafting and final quality review.
2. **Reference policy checker**: a standard-library Python CLI evaluates structured assertions supplied by a user or assistant. It fails closed on malformed input or inconsistent candidate IDs, and blocks drafting on failed or unknown hard gates.

```mermaid
flowchart TD
    A[Candidate and private profile] --> B{Identity verified?}
    B -->|No| X[Stop and clarify]
    B -->|Yes| C{Output choice}
    C --> D[Vacancy research and evidence map]
    D --> E{Hard gates and essential evidence}
    E -->|Failed| N[NAY: no drafting]
    E -->|Unknown| U[Clarify and reassess]
    E -->|Cleared| F[Fit judgement]
    F --> G{Draft selected and fit sufficient?}
    G -->|No| H[Return assessment]
    G -->|Yes| I[Draft against approved master]
    I --> J{Final document checks}
    J -->|Fail or unknown| K[Mark draft; fix and recheck]
    K --> J
    J -->|Pass| L[Private delivery for human review]
```

## Data boundaries
The public repository contains rules, fictional fixtures and tests. Real profiles, original CVs, application files and credentials remain in the candidate's private storage. The selected candidate identifier must match the profile and evidence records before processing. IDs are not authentication; shared accounts need independent access controls.

## Decision policy
Fit is a manually reasoned sum of four bounded category scores (40,25,20,15). The reference checker uses an illustrative threshold of 70 for YAY and below 50 for NAY; 50-69 is conditional. Hard failure or confirmed essential gap takes precedence; unknown hard gate or essential evidence blocks drafting. The assistant must explain the actual rationale and may use a stricter judgement. The thresholds are design choices, not empirical hiring predictions.

## Integration boundary
The assistant may use authorised search/Drive/Docs tools if available. The checker never sends files, issues legal advice or edits storage. Formatting assertions must be checked by someone or a suitable document inspector against the final file; the CLI cannot independently verify them. No automated application submission.
