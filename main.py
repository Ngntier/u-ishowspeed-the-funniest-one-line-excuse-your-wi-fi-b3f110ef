import os
from pathlib import Path


def router_excuse():
    # Blinking red, in my own defence:
    return (
        "I didn't drop you; your microwave keeps shouting over my "
        "2.4 GHz channel, and I'm a router, not a referee for "
        "appliances with main-character energy."
    )


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        router_excuse() + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
