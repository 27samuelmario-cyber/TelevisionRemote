"""
Runs the Television Remote application and launches the main window.
"""
import sys
from PyQt6.QtWidgets import QApplication
from controller import RemoteController


def main() -> None:
    """
    Runs the application environment, create GUI window, and run loop.

    Returns:
        None
    """
    app: QApplication = QApplication(sys.argv)
    window: RemoteController = RemoteController()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
