"""Write the one-line group-chat argument-ending reply to entry.txt."""

import os

ENTRY = "Official notice: this argument is now adjourned until someone brings snacks, apologises first, and remembers we were originally choosing a restaurant."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
