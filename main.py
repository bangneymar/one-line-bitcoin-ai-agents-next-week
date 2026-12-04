from pathlib import Path

BUY_PART = "Next week AI agents all buy Bitcoin at $50,000, "
SELL_PART = "sell it at $49,000, "
FEE_PART = "and call the $1,000 loss a management fee."
def build_line():
    return BUY_PART + SELL_PART + FEE_PART

LINE = build_line()

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
