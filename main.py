import os

EXCUSE = "It worked on my machine until Friday's deploy met Java 17, a clock five hours ahead, and an env var with no documentation."


def main():
    line = EXCUSE.strip()
    if len(line) > 200 or not line:
        raise ValueError("excuse must be one line of at most 200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
