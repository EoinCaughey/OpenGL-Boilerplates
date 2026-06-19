"""
08_3d_scatter_cloud.py

Draw thousands of random 3D points with GLScatterPlotItem.
"""

from __future__ import annotations

import sys

import numpy as np
import pyqtgraph.opengl as gl
from PySide6.QtWidgets import QApplication, QMainWindow


class MainWindow(QMainWindow):
    """A static 3D point cloud demonstration."""

    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("08 - 3D Scatter Cloud")
        self.resize(900, 650)

        self.view = gl.GLViewWidget()
        self.view.setCameraPosition(distance=35, elevation=20, azimuth=40)
        self.setCentralWidget(self.view)

        grid = gl.GLGridItem()
        grid.setSize(30, 30)
        grid.setSpacing(2, 2)
        self.view.addItem(grid)

        point_count = 5000

        # Each row is one 3D point: [x, y, z].
        # Larger coordinate ranges spread the cloud farther apart.
        # Smaller coordinate ranges make the cloud denser.
        positions = np.random.normal(loc=0.0, scale=6.0, size=(point_count, 3))

        # Colors are RGBA floats in the range 0.0 to 1.0.
        # Here the color changes with height so the 3D shape is easier to read.
        z_values = positions[:, 2]
        normalized_z = (z_values - z_values.min()) / (np.ptp(z_values) + 1e-9)
        colors = np.column_stack(
            [
                normalized_z,
                0.7 * np.ones(point_count),
                1.0 - normalized_z,
                0.75 * np.ones(point_count),
            ]
        )

        self.cloud = gl.GLScatterPlotItem(
            pos=positions,
            color=colors,
            size=4.0,  # Try changing this: larger points are easier to inspect.
            pxMode=True,
        )
        self.view.addItem(self.cloud)

        self.statusBar().showMessage("Orbit the camera to understand the 3D cloud")


def main() -> int:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())


# ---------------------------------------------------------------------------
# Point cloud applications
# ---------------------------------------------------------------------------
#
# LIDAR:
# Laser scanners return millions of 3D points measured from the real world.
#
# Scientific visualization:
# Points can represent particles, stars, molecules, cell detections, or samples
# from a numerical simulation.
#
# Where to adjust:
# - point_count controls how many points are drawn.
# - positions controls where they are.
# - colors controls their appearance.
# - size controls the point size.
#
# Common beginner mistake:
# Using Python loops to update one point at a time. Numpy arrays let graphics
# libraries consume large batches of data efficiently.
