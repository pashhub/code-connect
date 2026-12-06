"""code-connect starter.

A tiny example to show code running and connecting.
Run with: python3 main.py
"""


def connect() -> str:
    """Pretend to connect — replace this with your real connection."""
    return "connected"


def main() -> None:
    status = connect()
    print("Hello from code-connect!")
    print(f"Status: {status}")


if __name__ == "__main__":
    main()
