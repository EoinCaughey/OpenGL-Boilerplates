"""
09_trajectory_visualization.py

Animate a moving object that leaves a path behind it.
"""

from __future__ import annotations

import math
import sys

import numpy as np
import pyqtgraph.opengl as gl
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow


class MainWindow(QMainWindow):
    """A simple trajectory visualization with a moving marker and trail."""

    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("09 - Trajectory Visualization")
        self.resize(900, 650)

        self.view = gl.GLViewWidget()
        self.view.setCameraPosition(distance=35, elevation=25, azimuth=45)
        self.setCentralWidget(self.view)

        grid = gl.GLGridItem()
        grid.setSize(30, 30)
        grid.setSpacing(2, 2)
        self.view.addItem(grid)

        self.time_value: float = 0.0
        self.history: list[list[float]] = []
        self.max_history_length: int = 500

        self.trail = gl.GLLinePlotItem(
            pos=np.zeros((1, 3)),
            color=(1.0, 0.8, 0.1, 1.0),
            width=3,
            antialias=True,
        )
        self.view.addItem(self.trail)

        self.marker = gl.GLScatterPlotItem(
            pos=np.zeros((1, 3)),
            color=(1.0, 0.2, 0.1, 1.0),
            size=14,
            pxMode=True,
        )
        self.view.addItem(self.marker)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_scene)
        self.timer.start(16)

    def motion_equation(self, t: float) -> list[float]:
        """Return the 3D position of the object at time t."""

        # Try changing these equations.
        # Larger multipliers make wider or faster motion.
        # Smaller multipliers make the path tighter or slower.
        x = 10.0 * math.cos(t)
        y = 10.0 * math.sin(t)
        z = 4.0 * math.sin(t * 0.5)
        return [x, y, z]

    def update_scene(self) -> None:
        """Advance time, update the marker, and redraw the trail."""

        self.time_value += 0.03
        current_position = self.motion_equation(self.time_value)

        self.history.append(current_position)
        if len(self.history) > self.max_history_length:
            self.history.pop(0)

        history_array = np.array(self.history, dtype=float)
        self.trail.setData(pos=history_array)
        self.marker.setData(pos=np.array([current_position], dtype=float))


def main() -> int:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())


# ---------------------------------------------------------------------------
# Trajectory concepts
# ---------------------------------------------------------------------------
#
# A trajectory is a record of where something has been over time.
#
# Path history:
# self.history stores old positions so we can draw a trail.
#
# Flight paths:
# Aircraft and drones are often visualized as a current position plus a recent
# path history.
#
# Satellite orbits:
# Orbital visualizers use the same idea, but the motion equations come from
# physics and gravity instead of simple sine/cosine functions.
#
# Common beginner mistake:
# Letting the history grow forever. Long-running applications should cap stored
# history or stream it to disk.
