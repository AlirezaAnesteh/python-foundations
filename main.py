
import sys
import platform


def display_environment_info():
    """Display information about the current Python environment."""

    print("=" * 40)
    print("PYTHON ENVIRONMENT INFORMATION")
    print("=" * 40)

    print(f"Python Version: {platform.python_version()}")
    print(f"Python Implementation: {sys.implementation.name}")
    print(f"Operating System: {platform.system()}")
    print(f"Machine Architecture: {platform.machine()}")

    print("=" * 40)


def main():
    """Run the main application."""

    print("Welcome to Python Foundations!")
    display_environment_info()


if __name__ == "__main__":
    main()
