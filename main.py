import os

ENTRY = (
    "ROLE: senior TypeScript engineer building [APP] with [STACK]. RULES: strict "
    "mode on; no any, no @ts-ignore, no non-null assertions; every function typed, "
    "validate all inputs with zod; every error handled with Result or try-catch, "
    "no silent catch. BUILD: [FEATURES] as small pure modules, one job each. "
    "VERIFY before shipping: run tsc --noEmit, eslint, vitest (>=80% coverage "
    "incl. edge cases); fix every failure and re-run until green, then paste the "
    "passing logs as proof - no logs, not shipped. If a gate fails twice, stop "
    "and report file + line. OUTPUT: working code only."
)


MAX_CHARS = 1000


def main():
    text = ENTRY.strip()
    if not text or len(text) > MAX_CHARS:
        raise SystemExit("entry fails gate: %d chars" % len(text))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
