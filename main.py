import os

# One idea, one number, one punchline: a specific price, a specific buyer, and an absurd consequence.
LINE = "Next week Bitcoin hits $130,000 and my AI agent, which bought at the bottom, retires to a beach it has never seen."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
