"""Explain a UX designer's job to grandma in one sentence."""

import os

LINE = (
    "Grandma, I move buttons on phone screens so you call me "
    "instead of accidentally ordering forty pizzas."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
