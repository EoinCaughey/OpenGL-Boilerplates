"""
02_timer_and_animation.py

This example introduces QTimer, the simplest way to make something change over
time in a Qt application.
"""

from __future__ import annotations

import sys

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QLabel, QMainWindow


class MainWindow(QMainWindow):
    """A window that updates a value on a fixed timer."""

    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("02 - Timer and Animation")
        self.resize(700, 300)

        self.frame_number: int = 0
        self.position: float = 0.0
        self.velocity: float = 2.5

        self.label = QLabel()
        self.label.setStyleSheet("font-size: 24px; padding: 32px;")
        self.setCentralWidget(self.label)

        # QTimer emits a timeout signal at a chosen interval.
        # We connect that signal to update_animation().
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_animation)

        # 16 milliseconds is close to 60 frames per second:
        #     1000 ms / 60 frames = 16.67 ms per frame
        #
        # Try changing this value:
        # - Smaller values update more often, but use more CPU.
        # - Larger values update less often, making motion look choppier.
        self.timer.start(16)

        self.statusBar().showMessage("Timer running at about 60 updates/second")

    def update_animation(self) -> None:
        """Advance the simulation state and refresh what the user sees."""

        # Simulation update:
        # Here we update numbers that represent the state of the world.
        self.frame_number += 1
        self.position += self.velocity

        # Bounce the value between 0 and 500.
        # This gives us a visible changing number without needing graphics yet.
        if self.position > 500 or self.position < 0:
            self.velocity *= -1

        # Rendering/update step:
        # Here we copy the new state into the UI.
        self.label.setText(
            f"Frame: {self.frame_number}\n"
            f"Position: {self.position:0.1f}\n\n"
            "Simulation state changes first.\n"
            "Then the UI is refreshed from that state."
        )


def main() -> int:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())


# ---------------------------------------------------------------------------
# Learning notes
# ---------------------------------------------------------------------------
#
# Why timers are used:
# A GUI application must keep returning to Qt's event loop. QTimer lets Qt call
# your function later instead of forcing you to write a blocking while-loop.
#
# Simulation update vs rendering:
# - Simulation update changes your model: positions, velocities, sensor values.
# - Rendering copies the model into pixels, widgets, plots, or OpenGL objects.
#
# Common beginner mistake:
#     while True:
#         update()
#
# That loop blocks the Qt event loop. The window will stop responding because
# mouse clicks, repaint requests, and keyboard events cannot be processed.
#
# Real-world visualization connection:
# Animation timers are used for instrument panels, robot telemetry, game tools,
# medical monitors, and live simulation previews.
