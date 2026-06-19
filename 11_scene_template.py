"""
11_scene_template.py

A reusable starting template for future 3D visualization projects.
"""

from __future__ import annotations

import sys

import numpy as np
import pyqtgraph.opengl as gl
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow


def make_axis(points: list[list[float]], color: tuple[float, float, float, float]) -> gl.GLLinePlotItem:
    """Create a colored axis line from two points."""

    return gl.GLLinePlotItem(
        pos=np.array(points, dtype=float),
        color=color,
        width=3,
        antialias=True,
    )


class MainWindow(QMainWindow):
    """Reusable 3D visualization window with a timer-driven update hook."""

    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("11 - Reusable 3D Scene Template")
        self.resize(1000, 720)

        self.view = gl.GLViewWidget()
        self.setCentralWidget(self.view)

        # -------------------------------------------------------------------
        # Adjust camera here
        # -------------------------------------------------------------------
        #
        # distance: how far away the camera starts.
        # elevation: vertical angle in degrees.
        # azimuth: horizontal orbit angle in degrees.
        self.view.setCameraPosition(distance=30, elevation=25, azimuth=40)

        # -------------------------------------------------------------------
        # Add reference grid and axes
        # -------------------------------------------------------------------
        grid = gl.GLGridItem()
        grid.setSize(20, 20)
        grid.setSpacing(1, 1)
        self.view.addItem(grid)

        self.view.addItem(make_axis([[-10, 0, 0], [10, 0, 0]], (1, 0.1, 0.1, 1)))
        self.view.addItem(make_axis([[0, -10, 0], [0, 10, 0]], (0.1, 1, 0.1, 1)))
        self.view.addItem(make_axis([[0, 0, -10], [0, 0, 10]], (0.2, 0.4, 1, 1)))

        # -------------------------------------------------------------------
        # Add your objects here
        # -------------------------------------------------------------------
        #
        # Replace this example marker with your own GLMeshItem, GLScatterPlotItem,
        # GLLinePlotItem, or other OpenGL items.
        self.example_position = np.array([[0.0, 0.0, 2.0]], dtype=float)
        self.example_marker = gl.GLScatterPlotItem(
            pos=self.example_position,
            color=(1.0, 0.8, 0.1, 1.0),
            size=14,
            pxMode=True,
        )
        self.view.addItem(self.example_marker)

        # -------------------------------------------------------------------
        # Add UI controls here
        # -------------------------------------------------------------------
        #
        # Good next steps:
        # - Add QPushButton controls in a side panel.
        # - Add sliders for speed, scale, or opacity.
        # - Add checkboxes to toggle grid, axes, or layers.
        #
        # For now this template keeps the central idea clear: a 3D view plus a
        # timer calling update_scene().

        self.time_value = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_scene)
        self.timer.start(16)

        self.statusBar().showMessage("Use this file as a starting point")

    def update_scene(self) -> None:
        """Update simulation state and copy it into OpenGL items."""

        # -------------------------------------------------------------------
        # Update your simulation here
        # -------------------------------------------------------------------
        #
        # This is where positions, velocities, data values, and object transforms
        # should change over time.
        self.time_value += 0.03

        # Example: move the marker up and down.
        z = 2.0 + np.sin(self.time_value) * 1.5
        self.example_position[0] = [0.0, 0.0, z]

        # Copy the updated state into the render item.
        self.example_marker.setData(pos=self.example_position)


def main() -> int:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())


# ---------------------------------------------------------------------------
# Template guidance
# ---------------------------------------------------------------------------
#
# Keep a clean separation:
# - Store simulation data in ordinary Python/numpy variables.
# - Store visible objects as pyqtgraph OpenGL items.
# - In update_scene(), update the data first, then refresh the visible items.
#
# Common beginner mistake:
# Putting all code directly in the global scope. A MainWindow class gives your
# visualization a clear home and makes it easier to add controls later.
