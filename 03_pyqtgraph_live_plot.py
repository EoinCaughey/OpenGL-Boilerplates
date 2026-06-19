"""
03_pyqtgraph_live_plot.py

Live 2D plotting with pyqtgraph.

This example animates a sine wave by updating a curve with setData().
"""

from __future__ import annotations

import math
import sys

import numpy as np
import pyqtgraph as pg
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow


class MainWindow(QMainWindow):
    """A window containing one live-updating pyqtgraph PlotWidget."""

    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("03 - PyQtGraph Live Plot")
        self.resize(900, 500)

        # PlotWidget is a ready-made interactive plotting widget.
        # It supports pan, zoom, axes, labels, legends, and fast updates.
        self.plot_widget = pg.PlotWidget()
        self.setCentralWidget(self.plot_widget)

        self.plot_widget.setLabel("bottom", "x", units="radians")
        self.plot_widget.setLabel("left", "amplitude")
        self.plot_widget.showGrid(x=True, y=True, alpha=0.3)

        # x data is the horizontal coordinate of each sample.
        # More points make the curve smoother but require more work to draw.
        # Fewer points draw faster but can look jagged.
        self.x_data = np.linspace(0, 4 * math.pi, 500)

        # Create the plot line once. Later we update its data.
        # This is more efficient than creating a new line every frame.
        self.curve = self.plot_widget.plot(
            self.x_data,
            np.sin(self.x_data),
            pen=pg.mkPen(color="cyan", width=3),
        )

        self.phase: float = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_plot)
        self.timer.start(16)

    def update_plot(self) -> None:
        """Move the sine wave by changing its phase."""

        # The phase value shifts the sine wave left/right.
        # Try changing the increment:
        # - Larger increment = faster wave motion.
        # - Smaller increment = slower wave motion.
        self.phase += 0.05

        # y data is the vertical value at each x position.
        y_data = np.sin(self.x_data + self.phase)

        # setData() tells pyqtgraph to redraw this existing curve using new
        # arrays. This is the central technique for live plots.
        self.curve.setData(self.x_data, y_data)


def main() -> int:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())


# ---------------------------------------------------------------------------
# Ideas to try
# ---------------------------------------------------------------------------
#
# Sensor data:
# Replace y_data with readings from a temperature probe, accelerometer, or
# microphone.
#
# Stock prices:
# Let x_data represent time and y_data represent price. In real apps you would
# append new samples and remove old samples to keep a moving time window.
#
# Telemetry:
# Plot altitude, battery voltage, motor current, robot speed, or network delay.
#
# Common beginner mistake:
# Creating a new plot item every frame. That slowly fills the scene with many
# old curves. Create the curve once, then call setData().
