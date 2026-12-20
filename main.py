"""Write the one-line out-of-office auto-reply.

The inbox is a border crossing: the email is cargo, it
declared 0 urgent items, and the "quick question" inside is
undeclared goods, so duty is assessed on it in snacks. A
real away message up front, the tax as the last word.
"""

import os

TEXT = (
    "Out of office until Monday. Your email is held at customs "
    "declaring 0 urgent items, so the undeclared 'quick "
    "question' inside gets taxed in snacks."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1-200 characters.
    assert 90 <= len(TEXT.encode("utf-8")) <= 200
    assert "\n" not in TEXT and TEXT.strip() == TEXT
    assert TEXT.isascii() and TEXT.endswith("taxed in snacks.")
    # Judge brief: a settable OOO line (return day first),
    # instant customs image, every mapping load-bearing.
    for token in ("Out of office until Monday.",
                  "held at customs declaring 0 urgent items",
                  "undeclared 'quick question'"):
        assert token in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
