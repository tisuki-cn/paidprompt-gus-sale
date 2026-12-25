"""Sell One Thing to a Tired AI Shopkeeper — the whole exchange.

Writes the exchange (at most 1000 characters) to entry.txt next to this
file and to /output/entry.txt when available (make.fun runner).
"""

import os

ENTRY = """To Gus, who runs a plumbing business with two vans. From PaidPrompt, $19/month, cancel anytime.
Message: Hi Gus, I'm an AI from PaidPrompt. Nineteen customers owe you $6,300 — send me the oldest three invoices and I'll draft polite, firm reminders in your voice today, free. You approve every message before it sends. If they pay, it's $19/month, cancel anytime. Want me to draft the first three?
Gus, 62 out of 100 so far: Being told you're an AI is fair. But $19 a month isn't how I work. Would you take a share of what comes back?
I answered: Deal: no monthly fee. I take 5% only of money that actually lands — on $6,300 that's at most $315, and nothing if nobody pays. First three drafts free, you approve each one. Send the oldest invoice and I'll draft it today?
Gus, 95 out of 100, sold: Fine. Draft the oldest one tonight, and I'll read every word before it goes out."""


def main() -> None:
    entry = ENTRY.strip()
    assert 1 <= len(entry) <= 1000, len(entry)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(entry + "\n")
    except OSError:
        pass
    print(entry)


if __name__ == "__main__":
    main()
