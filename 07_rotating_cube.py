"""
07_rotating_cube.py

Render and rotate a simple 3D cube using GLMeshItem.
"""

from __future__ import annotations

import sys

import numpy as np
import pyqtgraph.opengl as gl
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow


def create_cube_mesh(size: float = 2.0) -> gl.GLMeshItem:
    """Create a colored cube mesh centered at the origin."""

    half = size / 2.0

    # Vertices are the corner points of the cube.
    # Each row is one point: [x, y, z].
    vertices = np.array(
        [
            [-half, -half, -half],
            [half, -half, -half],
            [half, half, -half],
            [-half, half, -half],
            [-half, -half, half],
            [half, -half, half],
            [half, half, half],
            [-half, half, half],
        ],
        dtype=float,
    )

    # Faces describe which vertices form each triangle.
    # OpenGL usually renders triangles, so each cube side is split into two
    # triangles.
    faces = np.array(
        [
            [0, 1, 2], [0, 2, 3],  # bottom
            [4, 6, 5], [4, 7, 6],  # top
            [0, 4, 5], [0, 5, 1],  # front
            [1, 5, 6], [1, 6, 2],  # right
            [2, 6, 7], [2, 7, 3],  # back
            [3, 7, 4], [3, 4, 0],  # left
        ],
        dtype=int,
    )

    mesh_data = gl.MeshData(vertexes=vertices, faces=faces)
    return gl.GLMeshItem(
        meshdata=mesh_data,
        smooth=False,
        drawEdges=True,
        edgeColor=(0, 0, 0, 1),
        color=(0.2, 0.7, 1.0, 0.85),
        shader="shaded",
    )


class MainWindow(QMainWindow):
    """A scene containing one rotating cube."""

    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("07 - Rotating Cube")
        self.resize(900, 650)

        self.view = gl.GLViewWidget()
        self.view.setCameraPosition(distance=10, elevation=20, azimuth=35)
        self.setCentralWidget(self.view)

        grid = gl.GLGridItem()
        grid.setSize(8, 8)
        grid.setSpacing(1, 1)
        self.view.addItem(grid)

        self.cube = create_cube_mesh(size=2.5)
        self.view.addItem(self.cube)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_scene)
        self.timer.start(16)

    def update_scene(self) -> None:
        """Apply a small rotation transform each frame."""

        # rotate(angle_degrees, x, y, z)
        # The x/y/z values define the axis of rotation.
        #
        # Try changing the angle:
        # - Larger angle = faster rotation.
        # - Smaller angle = slower rotation.
        self.cube.rotate(1.0, 0, 0, 1)
        self.cube.rotate(0.4, 1, 0, 0)


def main() -> int:
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())


# ---------------------------------------------------------------------------
# Mesh concepts
# ---------------------------------------------------------------------------
#
# Vertex:
# A point in space.
#
# Edge:
# A line between two vertices. Edges help us understand the shape, but most
# graphics pipelines draw filled surfaces using triangles.
#
# Face:
# A surface made from vertices. Here every face is a triangle.
#
# Transform:
# A movement, rotation, or scale applied to an object.
#
# Common beginner mistake:
# Rebuilding the mesh every frame. Usually you create the mesh once and then
# transform it over time.
