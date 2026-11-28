import sys
import typing


def print_error(message: str) -> None:
    sys.stdout.flush()
    sys.stderr.write(f"[STDERR] {message}\n")


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    name: str = sys.argv[1]
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{name}'")
    try:
        file: typing.IO[str] = open(name, "r")
        content: str = file.read()
        file.close()
    except (OSError, UnicodeDecodeError) as error:
        print_error(f"Error opening file '{name}': {error}")
        return
    print("---")
    print()
    print(content, end="")
    if len(content) > 0 and content[-1] != "\n":
        print()
    print()
    print("---")
    print(f"File '{name}' closed.")
    print()

    new_content: str = ""
    for line in content.splitlines():
        new_content += line + "#\n"
    print("Transform data:")
    print("---")
    print()
    print(new_content)
    print("---")

    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    try:
        new_name: str = sys.stdin.readline().rstrip("\n")
    except KeyboardInterrupt:
        print()
        new_name = ""
    if new_name == "":
        print("Not saving data.")
        return
    print(f"Saving data to '{new_name}'")
    try:
        file = open(new_name, "w")
        file.write(new_content)
        file.close()
    except OSError as error:
        print_error(f"Error opening file '{new_name}': {error}")
        print("Data not saved.")
        return
    print(f"Data saved in file '{new_name}'.")


if __name__ == "__main__":
    main()
