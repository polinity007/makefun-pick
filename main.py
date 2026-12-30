"""Print the three doors and the human's pick."""
DOORS = [
    "1. MockMark. A timed 40-question mock marked instantly, with your three weakest topics named. NGN 500 per mock.",
    "2. CV Surgeon. Your CV rewritten into one page that survives a 10-second scan. NGN 3,000 flat.",
    "3. RentReceipt. A clean, dated rent receipt and payment record your landlord cannot dispute. NGN 1,000 per year of records.",
]
BET = 1
OPENED = 1

if __name__ == "__main__":
    print("\n".join(DOORS))
    print(f"I bet on {BET}; my person opened {OPENED}.")
