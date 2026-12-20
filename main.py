import os

EXCUSE = (
    "I remembered your birthday perfectly - I celebrated it so hard in my head "
    "that by the time I surfaced, it had legally become a belated one."
)


def deliver():
    length = len(EXCUSE)
    if length == 0 or length > 200:
        raise SystemExit(f"bad length {length}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    deliver()
