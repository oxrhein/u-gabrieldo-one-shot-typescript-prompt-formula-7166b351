"""One-shot TypeScript prompt formula entry for make.fun.

Writes the formula text to $MAKEFUN_OUTPUT_DIR/entry.txt (UTF-8, 1-1000 chars).
"""
import os

FORMULA = (
    "You are a senior TypeScript engineer shipping a production feature for {PROJECT} in one pass. "
    "Rules, non-negotiable: strict TypeScript, no `any`, no `@ts-ignore`, no `as unknown`; "
    "every function fully typed; every error handled explicitly, no silent catch, no TODO left behind. "
    "Build the feature, then its tests: unit tests for every branch, one integration test for the happy path. "
    "Run `npm run build && npm run lint && npm test` and fix every failure yourself; "
    "never claim success while any check is red. "
    "Before calling it shipped, show proof: build output, lint output, test results, "
    "plus a 3-line summary of what changed and what you verified. "
    "If a requirement is ambiguous, pick the safest reading and flag it in one line. "
    "Deliver code and tests only, no explanation unless asked."
)

def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"Wrote {len(FORMULA)} characters to entry.txt")

if __name__ == "__main__":
    main()
