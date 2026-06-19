"""
04_pyqtgraph_scatter.py

Animate many 2D points using pyqtgraph.ScatterPlotItem.
"""

from __future__ import annotations

import sys

import numpy as np
import pyqtgraph as pg
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow


class MainWindow(QMainWindow):
    """A moving 2D particle cloud."""

    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("04 - PyQtGraph Scatter Particles")
        self.resize(900, 600)

        self.plot_widget = pg.PlotWidget()
        self.plot_widget.setAspectLocked(True)
        self.plot_widget.showGrid(x=True, y=True, alpha=0.2)
        self.plot_widget.setXRange(-100, 100)
        self.plot_widget.setYRange(-100, 100)
        self.setCentralWidget(self.plot_widget)

        # Simulation state:
        # positions and velocities are numbers that describe the particles.
        self.particle_count: int = 250
        self.positions = np.random.uniform(-80, 80, size=(self.particle_count, 2))
        self.velocities = np.random.uniform(-1.5, 1.5, size=(self.particle_count, 2))

        # Rendering state:
        # ScatterPlotItem is the drawable object that visualizes the positions.
        self.scatter = pg.ScatterPlotItem(
            size=8,  # Try changing this: larger points are easier to see.
            brush=pg.mkBrush(80, 180, 255, 180),
            pen=None,
        )
        self.plot_widget.addItem(self.scatter)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_particles)
        self.timer.start(16)

    def update_particles(self) -> None:
        """Move particles and draw their new positions."""

        self.positions += self.velocities

        # Bounce particles off a square boundary.
        outside = np.abs(self.positions) > 95
        self.velocities[outside] *= -1

        # setData() updates the rendering state from the simulation state.
        self.scatter.setData(pos=self.positions)


def main() -> int:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())


# ---------------------------------------------------------------------------
# Concepts
# ---------------------------------------------------------------------------
#
# Point clouds:
# A point cloud is a collection of positions. Each point may represent a
# particle, a measured location, a star, a data sample, or a scan point.
#
# Simulation state vs rendering state:
# - positions and velocities are the simulation.
# - ScatterPlotItem is how we show that simulation on screen.
#
# Common beginner mistake:
# Storing each particle as a separate widget. That is far too heavy. Graphics
# libraries draw many points inside one graphics item for speed.
#
# Real-world visualization connection:
# Particle systems, crowd simulations, GPS traces, microscope detections, and
# robot localization maps all use variations of this idea.
