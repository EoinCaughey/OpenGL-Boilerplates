"""
01_basic_window.py

A first PySide6 application.

Run from a terminal with:
    python 01_basic_window.py

This file introduces the minimum structure used by almost every Qt
application:
    1. Create a QApplication.
    2. Create a window.
    3. Show the window.
    4. Start the event loop with app.exec().
"""

from __future__ import annotations

import sys

from PySide6.QtWidgets import QApplication, QLabel, QMainWindow


# ---------------------------------------------------------------------------
# Main window
# ---------------------------------------------------------------------------


class MainWindow(QMainWindow):
    """The main top-level window for this tiny application."""

    def __init__(self) -> None:
        super().__init__()

        # The title appears in the operating system's window frame.
        # Try changing this string to personalize the window.
        self.setWindowTitle("01 - Basic Qt Window")

        # Window size is measured in pixels.
        # Larger numbers create a bigger starting window.
        # Smaller numbers create a more compact starting window.
        self.resize(800, 500)

        # QLabel is a simple widget that displays text.
        # In larger apps this could be replaced with plots, buttons, 3D views,
        # dashboards, forms, or any other Qt widget.
        label = QLabel(
            "Hello Qt.\n\n"
            "This is a QMainWindow with a central QLabel.\n"
            "Resize the window and notice that Qt handles repainting for you."
        )
        label.setStyleSheet("font-size: 20px; padding: 32px;")
        self.setCentralWidget(label)

        # A status bar is useful for lightweight feedback such as coordinates,
        # loading messages, selected item names, or frame timing.
        self.statusBar().showMessage("Ready")


# ---------------------------------------------------------------------------
# Application entry point
# ---------------------------------------------------------------------------


def main() -> int:
    """Create the application and start Qt's event loop."""

    # QApplication represents the whole GUI application.
    #
    # It reads command-line arguments, connects to the operating system's window
    # system, manages application-wide settings, and owns the event loop.
    #
    # Common beginner mistake:
    # Creating widgets before QApplication exists. Qt widgets need a running
    # application object because they depend on global GUI resources.
    app = QApplication(sys.argv)

    window = MainWindow()

    # show() asks the operating system to display the window.
    # Without this call, the window object exists in memory but is invisible.
    window.show()

    # app.exec() starts the event loop.
    #
    # The event loop is a loop managed by Qt. It waits for events such as mouse
    # movement, keyboard input, resize requests, paint requests, and timer ticks.
    #
    # Qt applications remain responsive because they repeatedly return control
    # to this loop. If you run a long while-loop on the main thread, Qt cannot
    # process input or repaint the screen.
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())


# ---------------------------------------------------------------------------
# Where to go next
# ---------------------------------------------------------------------------
#
# 1. Change the window title and size.
# 2. Replace QLabel with another widget such as QPushButton or QTextEdit.
# 3. Add a menu bar or toolbar.
# 4. Learn QTimer in 02_timer_and_animation.py.
# 5. Remember the big idea:
#       A GUI program is not a script that runs once from top to bottom.
#       It is an event-driven program that reacts to events over time.
#
# Real-world visualization connection:
# Scientific and engineering visualization tools usually start exactly like
# this. The central widget later becomes a plot, 3D scene, image viewer, map,
# simulation viewport, or monitoring dashboard.
