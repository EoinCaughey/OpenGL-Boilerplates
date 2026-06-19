"""
12_learning_notes.py

This file is intentionally written as a reference document, not as runnable
application code.

You can still run it with Python, but it will simply exit because everything is
inside this large documentation string.
"""


# ---------------------------------------------------------------------------
# QApplication
# ---------------------------------------------------------------------------
#
# QApplication is the object that represents your whole Qt GUI program.
#
# It connects your Python code to the operating system's windowing system. It
# knows about screens, mouse input, keyboard input, application settings, and
# the main event loop.
#
# A common beginner question is: "Why do I need QApplication if I already have a
# window?" The answer is that a window is only one object inside the application.
# QApplication is the manager that lets all GUI objects receive events and draw.
#
#
# ---------------------------------------------------------------------------
# Event loops
# ---------------------------------------------------------------------------
#
# Most beginner Python programs run from top to bottom and then finish.
# GUI programs are different. They start, create a window, and then wait.
#
# The event loop is the waiting-and-dispatching system. It repeatedly asks:
# - Did the mouse move?
# - Was a key pressed?
# - Did the window resize?
# - Did a timer fire?
# - Does something need repainting?
#
# app.exec() starts this loop. Without it, your window may appear briefly and
# then the Python process will end.
#
# Important habit:
# Do not block the event loop with long while-loops. Use QTimer, threads, or
# worker processes for long-running work.
#
#
# ---------------------------------------------------------------------------
# QTimer
# ---------------------------------------------------------------------------
#
# QTimer asks Qt to call a function later or repeatedly.
#
# For animation, you often start a timer at about 16 ms:
#
#     1000 ms / 60 frames per second = 16.67 ms per frame
#
# This does not guarantee perfect 60 fps. It means "please call me roughly this
# often when the event loop has time."
#
# In visualization programs, a timer commonly does two things:
# 1. Update the simulation or data model.
# 2. Refresh the visual objects from that model.
#
#
# ---------------------------------------------------------------------------
# Coordinate systems
# ---------------------------------------------------------------------------
#
# A coordinate system defines how numbers map to positions.
#
# In 2D:
#     (x, y)
#
# In 3D:
#     (x, y, z)
#
# In many pyqtgraph OpenGL examples:
# - X and Y form the ground plane.
# - Z is vertical.
#
# Always check the convention. Some tools use Y as the up axis instead.
#
# Beginners often feel lost in 3D because the same point can look different
# depending on camera angle. Use grids and axes while learning.
#
#
# ---------------------------------------------------------------------------
# Camera concepts
# ---------------------------------------------------------------------------
#
# A 3D scene contains objects. A camera defines how those objects are viewed.
#
# Useful camera terms:
# - Distance: how far the camera is from the target.
# - Elevation: vertical angle above or below the scene.
# - Azimuth: horizontal orbit angle around the scene.
# - Pan: moving the target/view sideways.
# - Zoom: changing camera distance or lens scale.
#
# Moving the camera does not move the objects. It changes your view of them.
#
#
# ---------------------------------------------------------------------------
# Vertices
# ---------------------------------------------------------------------------
#
# A vertex is a point used to build geometry.
#
# A cube has eight corner vertices. A triangle has three vertices. A point cloud
# may have thousands or millions of vertices where each vertex is drawn as a dot.
#
# Vertex data is usually stored in arrays because graphics hardware is designed
# to process large batches of numeric data efficiently.
#
#
# ---------------------------------------------------------------------------
# Meshes
# ---------------------------------------------------------------------------
#
# A mesh is a surface made from vertices and faces.
#
# The most common face type is a triangle. Even shapes that look like squares or
# smooth curved surfaces are often made from many triangles.
#
# Mesh data usually includes:
# - Vertex positions.
# - Face indices saying which vertices form each triangle.
# - Optional colors, normals, or texture coordinates.
#
# Real-world uses:
# - CAD parts.
# - Terrain.
# - Medical anatomy.
# - Simulation surfaces.
# - Game objects.
#
#
# ---------------------------------------------------------------------------
# Transformations
# ---------------------------------------------------------------------------
#
# A transformation changes an object's position, orientation, or size.
#
# Main transform types:
# - Translation: move.
# - Rotation: turn.
# - Scale: resize.
#
# A common beginner mistake is applying a translation every frame without
# resetting the previous transform. The object drifts because each movement is
# added on top of the last.
#
# A helpful mental model:
# - Geometry defines the object's shape.
# - Transformations define where that shape appears.
#
#
# ---------------------------------------------------------------------------
# Point clouds
# ---------------------------------------------------------------------------
#
# A point cloud is a set of many independent points in space.
#
# Each point may represent:
# - A LIDAR measurement.
# - A particle in a simulation.
# - A star in an astronomy dataset.
# - A detected cell in microscopy.
# - A sample from a mathematical function.
#
# Point clouds are often easier to draw than meshes because there are no faces.
# They can still be large, so arrays and batch rendering matter.
#
#
# ---------------------------------------------------------------------------
# Trajectories
# ---------------------------------------------------------------------------
#
# A trajectory is a path through space over time.
#
# The current position tells you where an object is now. The trajectory tells
# you where it has been. In many applications, the path is just as important as
# the current point.
#
# Examples:
# - Aircraft tracks.
# - Satellite orbits.
# - Robot routes.
# - Ballistics.
# - Human motion capture.
#
# Store a limited history for live visualizations so memory usage stays bounded.
#
#
# ---------------------------------------------------------------------------
# Rendering loops
# ---------------------------------------------------------------------------
#
# A rendering loop is the repeated process of drawing the scene.
#
# In many simple Qt programs, QTimer acts like the animation loop:
#
#     timer fires -> update data -> update visual objects -> Qt repaints
#
# Larger engines may separate simulation rate from render rate. For example, a
# physics simulation might update at 120 Hz while the screen renders at 60 Hz.
#
# Why separate them?
# - Physics can stay stable.
# - Rendering can adapt to screen performance.
# - Slow frames do not have to break the simulation.
#
#
# ---------------------------------------------------------------------------
# OpenGL pipeline
# ---------------------------------------------------------------------------
#
# OpenGL is a graphics API. It sends geometry and drawing commands to the GPU.
#
# A simplified pipeline:
# 1. Your Python code prepares arrays of vertices, colors, and indices.
# 2. The graphics library sends that data to OpenGL.
# 3. The vertex shader processes each vertex.
# 4. Triangles or points are assembled.
# 5. The fragment shader decides the color of pixels/fragments.
# 6. The final image appears in the window.
#
# PyQtGraph hides much of this at first. That is useful while learning because
# you can explore scene structure, camera movement, and data updates before
# writing shaders directly.
#
#
# ---------------------------------------------------------------------------
# Vertex shaders
# ---------------------------------------------------------------------------
#
# A vertex shader is a small program that runs on the GPU for each vertex.
#
# It commonly:
# - Receives a vertex position.
# - Applies model, view, and projection transformations.
# - Passes data such as color or texture coordinates onward.
#
# Model transform:
# Places an object in the world.
#
# View transform:
# Represents the camera.
#
# Projection transform:
# Converts 3D camera-space coordinates into 2D screen-like coordinates.
#
#
# ---------------------------------------------------------------------------
# Fragment shaders
# ---------------------------------------------------------------------------
#
# A fragment shader is a small GPU program that helps decide pixel color.
#
# It may use:
# - A constant color.
# - Lighting calculations.
# - Textures.
# - Surface normals.
# - Transparency.
#
# When you eventually write OpenGL shader code, vertex shaders answer "where
# does this geometry go?" and fragment shaders answer "what color does it look
# like here?"
#
#
# ---------------------------------------------------------------------------
# Suggested practice
# ---------------------------------------------------------------------------
#
# 1. Run one file at a time.
# 2. Change one number and observe what happens.
# 3. Read the comments near that number.
# 4. Break the code on purpose, then fix it.
# 5. Keep notes about cause and effect.
#
# The goal is not memorizing every class name. The goal is building a mental
# model: event loop, timer, data, visual object, camera, coordinates, transform.
