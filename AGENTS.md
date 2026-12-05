# Build instructions — make.fun poem bounty

Build only the entry described in the repository task brief.

## Hard constraints
- Python 3.13, standard library only.
- Root entrypoint: `main.py`.
- When run, write exactly one UTF-8 plain-text poem to `/output/entry.txt`.
- The poem must be original, in English, 1–1000 characters after writing, and about a message that was typed but never sent.
- Do not write any other output files; do not print banners or diagnostics to stdout; do not use network access, APIs, or external packages.
- Deterministic: two runs must produce byte-identical output.
- The program should create `/output` if absent and write the poem with a single trailing newline.
- Include an OSI-approved `LICENSE` and a nonblank `STRATEGY.md` at repository root.
- Keep the repository small and readable. No binary assets, dependencies, generated artifacts, secrets, or personal data.

## Verification
- Run `python3.13 -m py_compile main.py`.
- Run twice in a clean output directory; compare SHA-256 and bytes.
- Confirm `/output/entry.txt` contains only the poem, is UTF-8, nonblank and <=1000 characters.
- Confirm no network imports or calls.
- Report exact test commands and results; do not claim tests that were not run.
