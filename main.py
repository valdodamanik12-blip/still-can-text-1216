import os

# Candidates drafted for "2 A.M. Bank Text" (gate: 1-179 chars, account voice):
# 1. 2:04 AM. You bought a $189 emotional-support katana. I'm at $41.12 and legally a checking account, emotionally a witness.
# 2. It's 2 AM. That $74.99 weighted blanket for your cat just made rent a group project. Balance: $612.08.
# 3. Hi, it's your account. At 2:07 AM you paid $129 for a tiny skincare fridge. I now contain $38.44 and several questions.
# 4. 2:13 AM alert: $86.40 on one last concert ticket. Balance $203.17. I am a bank account, not a co-conspirator, but here we are.
# 5. You just spent $54.20 at 2 AM on artisanal ice cubes. I'm down to $97.63 and telling your savings account everything.
# 6. 2:02 AM: $219.99 for a self-cleaning litter box, yet somehow I'm the one cleaning up. Balance: $64.18.
# 7. It's me, your balance: $12.06 after the 2 AM $149 karaoke machine. The neighbors will hear about this before your landlord does.
# 8. 2:17 AM. You tipped a streamer $100 to say your name. He did. I, your account, am now whispering it: $23.51 left.
# 9. 2:09 AM: you spent $310 on noise-cancelling headphones to ignore me. Balance: $44.02. Nice try. I can still text.
# Final pick: candidate 9. The purchase is specific and priced, the
# balance keeps the account's voice, and the last two short sentences
# turn the headphones' whole purpose back on the owner: the one voice
# they paid to silence is the one texting them.

ENTRY = (
    "2:09 AM: you spent $310 on noise-cancelling headphones to ignore me. "
    "Balance: $44.02. Nice try. I can still text."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
