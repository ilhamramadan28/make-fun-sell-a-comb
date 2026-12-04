import os

LINE = "A life jacket for your shark, only $12, because even the ocean's top predator deserves to float through its midlife crisis in style."


def main():
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
