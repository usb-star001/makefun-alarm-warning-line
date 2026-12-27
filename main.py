import os

LINE = "Shh, you're only the 6:30 warning alarm. The 6:45 one does the real work, so stop auditioning for its job."


def main():
    # One line, 1-160 characters, UTF-8: the whole entry.
    assert 1 <= len(LINE) <= 160
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
