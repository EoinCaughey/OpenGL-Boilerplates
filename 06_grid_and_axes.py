"""
06_grid_and_axes.py

Draw a 3D grid and colored coordinate axes.
"""

from __future__ import annotations

import sys

import numpy as np
import pyqtgraph.opengl as gl
from PySide6.QtWidgets import QApplication, QMainWindow


def make_axis(start: tuple[float, float, float], end: tuple[float, float, float], color: tuple[float, float, float, float]) -> gl.GLLinePlotItem:
    """Create a single colored axis line."""

    points = np.array([start, end], dtype=float)
    return gl.GLLinePlotItem(pos=points, color=color, width=3, antialias=True)


def make_x_axis(length: float = 10.0) -> gl.GLLinePlotItem:
    """Create the X axis. Conventionally shown in red."""

    return make_axis((-length, 0, 0), (length, 0, 0), (1, 0.1, 0.1, 1))


def make_y_axis(length: float = 10.0) -> gl.GLLinePlotItem:
    """Create the Y axis. Conventionally shown in green."""

    return make_axis((0, -length, 0), (0, length, 0), (0.1, 1, 0.1, 1))


def make_z_axis(length: float = 10.0) -> gl.GLLinePlotItem:
    """Create the Z axis. Conventionally shown in blue."""

    return make_axis((0, 0, -length), (0, 0, length), (0.2, 0.4, 1, 1))


class MainWindow(QMainWindow):
    """A 3D coordinate-system reference scene."""

    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("06 - Grid and Axes")
        self.resize(900, 650)

        self.view = gl.GLViewWidget()
        self.view.setCameraPosition(distance=28, elevation=25, azimuth=40)
        self.setCentralWidget(self.view)

        grid = gl.GLGridItem()
        grid.setSize(20, 20)
        grid.setSpacing(1, 1)
        self.view.addItem(grid)

        # Try changing length:
        # - Larger values make the axes extend beyond the grid.
        # - Smaller values make the axes focus near the origin.
        axis_length = 10.0
        self.view.addItem(make_x_axis(axis_length))
        self.view.addItem(make_y_axis(axis_length))
        self.view.addItem(make_z_axis(axis_length))

        self.statusBar().showMessage("Red = X, Green = Y, Blue = Z")


def main() -> int:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())


# ---------------------------------------------------------------------------
# Coordinate systems
# ---------------------------------------------------------------------------
#
# A 3D point is usually written as:
#
#       (x, y, z)
#
# In this example:
#       X moves left/right across the ground plane.
#       Y moves forward/back across the ground plane.
#       Z moves up/down.
#
# Top-down view:
#
#              +Y
#               |
#               |
#     -X -------+------- +X
#               |
#               |
#              -Y
#
# Side view:
#
#              +Z
#               |
#               |
#               +------- ground plane
#
# Common beginner mistake:
# Mixing up which axis means "up". Different tools use different conventions.
# Many graphics tools use Y-up; many scientific/engineering visualizations use
# Z-up. Always check the convention in the project you are using.
