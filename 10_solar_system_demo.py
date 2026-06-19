"""
10_solar_system_demo.py

A small Sun-Earth-Moon scene demonstrating multiple moving objects and
parent-child style movement.
"""

from __future__ import annotations

import math
import sys

import numpy as np
import pyqtgraph.opengl as gl
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow


def sphere(radius: float, color: tuple[float, float, float, float]) -> gl.GLMeshItem:
    """Create a shaded sphere mesh."""

    mesh_data = gl.MeshData.sphere(rows=24, cols=48, radius=radius)
    return gl.GLMeshItem(meshdata=mesh_data, color=color, smooth=True, shader="shaded")


def orbit_line(radius: float, color: tuple[float, float, float, float]) -> gl.GLLinePlotItem:
    """Create a circular orbit guide in the X/Y plane."""

    angles = np.linspace(0, 2 * math.pi, 180)
    points = np.column_stack(
        [radius * np.cos(angles), radius * np.sin(angles), np.zeros_like(angles)]
    )
    return gl.GLLinePlotItem(pos=points, color=color, width=1, antialias=True)


class MainWindow(QMainWindow):
    """A simplified orbit scene."""

    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("10 - Solar System Demo")
        self.resize(950, 700)

        self.view = gl.GLViewWidget()
        self.view.setCameraPosition(distance=45, elevation=30, azimuth=45)
        self.setCentralWidget(self.view)

        # grid = gl.GLGridItem()
        # grid.setSize(40, 40)
        # grid.setSpacing(5, 5)
        # self.view.addItem(grid)

        self.sun = sphere(2.5, (1.0, 0.75, 0.05, 1.0))
        self.earth = sphere(1.0, (0.1, 0.4, 1.0, 1.0))
        self.moon = sphere(0.35, (0.8, 0.8, 0.85, 1.0))

        self.view.addItem(self.sun)
        self.view.addItem(self.earth)
        self.view.addItem(self.moon)

        self.view.addItem(orbit_line(12.0, (0.4, 0.6, 1.0, 0.5)))

        self.earth_orbit_radius = 12.0
        self.moon_orbit_radius = 2.2
        self.time_value = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_scene)
        self.timer.start(16)

    def update_scene(self) -> None:
        """Move Earth around the Sun and Moon around Earth."""

        self.time_value += 0.005

        # World coordinates:
        # Earth's position is measured relative to the whole scene origin, where
        # the Sun is located.
        earth_x = self.earth_orbit_radius * math.cos(self.time_value)
        earth_y = self.earth_orbit_radius * math.sin(self.time_value)
        earth_z = 0.0

        # Local-to-world idea:
        # The Moon's orbit is calculated around Earth first, then added to the
        # Earth's world position.
        moon_angle = self.time_value * 5.0
        moon_local_x = self.moon_orbit_radius * math.cos(moon_angle)
        moon_local_y = self.moon_orbit_radius * math.sin(moon_angle)

        moon_world_x = earth_x + moon_local_x
        moon_world_y = earth_y + moon_local_y
        moon_world_z = earth_z

        # resetTransform() clears the previous frame's translation before
        # applying the new one. Without it, translations would accumulate.
        self.earth.resetTransform()
        self.earth.translate(earth_x, earth_y, earth_z)

        self.moon.resetTransform()
        self.moon.translate(moon_world_x, moon_world_y, moon_world_z)

        self.sun.rotate(0.3, 0, 0, 1)
        self.earth.rotate(1.0, 0, 0, 1)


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
# Local coordinates:
# Coordinates measured relative to a nearby object or parent.
#
# World coordinates:
# Coordinates measured relative to the whole scene.
#
# Transformations:
# Translation moves an object. Rotation turns an object. Scale changes its size.
#
# Common beginner mistake:
# Translating an object every frame without clearing the old transform. That
# makes it drift away because every movement stacks on top of the previous one.
