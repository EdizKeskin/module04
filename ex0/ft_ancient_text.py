import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    name: str = sys.argv[1]
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{name}'")
    try:
        file: typing.IO[str] = open(name, "r")
        content: str = file.read()
        file.close()
    except (OSError, UnicodeDecodeError) as error:
        print(f"Error opening file '{name}': {error}")
        return
    print("---")
    print()
    print(content, end="")
    if len(content) > 0 and content[-1] != "\n":
        print()
    print()
    print("---")
    print(f"File '{name}' closed.")


if __name__ == "__main__":
    main()
