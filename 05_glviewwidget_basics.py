"""
05_glviewwidget_basics.py

The first 3D viewport using pyqtgraph.opengl.GLViewWidget.
"""

from __future__ import annotations

import sys

import pyqtgraph.opengl as gl
from PySide6.QtWidgets import QApplication, QMainWindow


class MainWindow(QMainWindow):
    """A minimal window containing a 3D OpenGL view."""

    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("05 - GLViewWidget Basics")
        self.resize(900, 650)

        # GLViewWidget is an OpenGL-backed 3D viewport.
        # Think of it as a camera looking into a 3D scene.
        self.view = gl.GLViewWidget()
        self.setCentralWidget(self.view)

        # Camera distance controls how far the camera is from the scene center.
        # Larger distance = zoomed out.
        # Smaller distance = zoomed in.
        self.view.setCameraPosition(distance=20, elevation=20, azimuth=35)

        # Add a grid so there is something spatial to look at.
        grid = gl.GLGridItem()
        grid.setSize(20, 20)
        grid.setSpacing(1, 1)
        self.view.addItem(grid)

        self.statusBar().showMessage(
            "Mouse: left-drag orbit, wheel zoom, middle/right-drag pan"
        )


def main() -> int:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())


# ---------------------------------------------------------------------------
# Mouse controls
# ---------------------------------------------------------------------------
#
# Left mouse drag:
# Rotates/orbits the camera around the center of the scene. The objects are not
# actually rotating; your viewpoint is changing.
#
# Mouse wheel:
# Zooms by changing camera distance.
#
# Middle or right mouse drag:
# Pans the camera target sideways/up/down.
#
# Common beginner mistake:
# Confusing camera movement with object movement. Orbiting the view changes the
# camera, not the coordinates of the grid or objects.
#
# Real-world visualization connection:
# 3D modelling tools, CAD viewers, robotics viewers, medical volume viewers,
# and simulation tools all need camera controls like these.
