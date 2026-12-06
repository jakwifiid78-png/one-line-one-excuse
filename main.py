import os

ENTRY = "The game is delayed because our creative director finally played the build and called his own boss fight 'a screensaver with anger issues,' so we are rebuilding it out of professional shame."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
