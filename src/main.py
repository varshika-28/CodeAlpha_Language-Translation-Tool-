"""Entry point for the Language Translation Tool Streamlit application."""

from pathlib import Path
import sys

# Ensure the project root is on sys.path when launched via `streamlit run src/main.py`.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.ui import render_app


def main() -> None:
    """Start the Streamlit user interface."""
    render_app()


if __name__ == "__main__":
    main()
