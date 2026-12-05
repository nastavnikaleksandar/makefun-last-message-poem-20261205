# Strategy

## Design goals

- **Deterministic output**: The poem is a fixed string literal; no randomness, no timestamps, no system-dependent values. Two runs of `main.py` will produce byte-identical `/output/entry.txt`.
- **Standard library only**: Uses only `os` from the Python standard library — no third-party packages, no `random`, no `hashlib`, no `datetime`.
- **Minimal footprint**: The program consists of a single constant, a directory‑creation step, and a single file write. No stdout output, no error noise.
- **Thematic constraints**: The poem is about a message typed but never sent, using a concrete domestic image (the cursor's slow blink, a rinsed plate, warm keys left waiting) and a strong final turn (the unsent message cooling on the keys). The form is 7-line free verse, emotionally restrained without greeting‑card generality.

## Determinism

The entire program has a single entry point (`main()`) and a single string constant (`POEM`). The string is not modified, shuffled, or selected from a pool. `os.makedirs` is deterministic given the same path, and `open(..., "w")` overwrites the file each time. Therefore:

1. Run A: produces `/output/entry.txt` with `POEM + "\n"`.
2. Run B (clean output directory): produces identical `/output/entry.txt`.

The SHA-256 hash of the output file is constant across runs.

## Poem image and form

The chosen poem uses seven concrete, sequentially related images:

1. **the cursor blinks slow in the empty field** — the typing action, patience required
2. **you typed 'goodbye' then deleted it** — the core unsent action
3. **the words vanish but the cursor keeps time** — the cursor persists as a metronome for what wasn't said
4. **the screen goes dark but the cursor remains** — the lingering presence even after closure
5. **a ghost line where your sentence was** — the residual trace, a pale remnant
6. **the blank waits like a rinsed plate** — a domestic metaphor for an emptied vessel, clean and ready
7. **the unsent message cools on the keys** — the final image: warmth fading from the keys that typed the message, the message growing cool as the moment passes

The rhythm is controlled by line breaks and enjambment; the final line pivots from the blank/ rinsed plate metaphor to the specific physical image of cooling keys, delivering the strong turn the rubric requires.

## File plan

| File | Purpose |
|------|---------|
| `main.py` | Entrypoint: writes the poem to `/output/entry.txt` |
| `STRATEGY.md` | Documents design choices and determinism |
| `LICENSE` | OSI‑approved MIT license granting permission to use, modify, and distribute this entry |