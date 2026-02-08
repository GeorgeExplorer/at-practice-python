import sys

def format_report(login: str) -> str:
    """Return the full report text (multiple lines)."""
    raise NotImplementedError

def main():
    # Read one line from stdin
    input_data = sys.stdin.readline()
    print(format_report(input_data))

if __name__ == '__main__':
    main()
