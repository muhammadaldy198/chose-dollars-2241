"""Write the payments-bypass call for the judge."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: $482B "
    "of crypto payments chose dollars, not Bitcoin; AI chose "
    "revenue."
)
OUTPUT = "/output/entry.txt"


def write_call():
    assert 1 <= len(CALL) <= 180
    # Payments picked dollars, builders picked income.
    pay_dir = os.path.dirname(OUTPUT)
    os.makedirs(pay_dir, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
