import pygame
from OpenGL.GL import *
from app import run, readFile
from glslprogram import Program
from meshes import setupParamyd
from matrix import Matrix
import numpy as np

# Load shaders
vsCode = readFile('./shaders/lab3-1.vert')
fsCode = readFile('./shaders/lab3.frag')

# Camera parameters
camRotX = np.radians(25.0) 
camRotY = np.radians(-7.0)   
camRadius = 100.0

EARTH_TILT = np.radians(23.5)

# Helper functions to decrease the repetion
def draw_body(program, model_matrix, color, draw_count):
    program.setUniformVec4("uColor", color)
    program.setUniformMat4("mModel", model_matrix)
    glDrawArrays(GL_TRIANGLES, 0, draw_count)


def planet_model(angle, orbit_radius, orbit_speed, rotation_value, scale, tilt=0.0):
    return (
        Matrix.makeTranslation(
            np.cos(angle * orbit_speed) * orbit_radius,
            0,
            np.sin(angle * orbit_speed) * orbit_radius
        ) @
        Matrix.makeRotationZ(tilt) @
        Matrix.makeRotationY(rotation_value) @
        Matrix.makeScale(scale)
    )


def init():
    global drawCount, program
    program = Program(vsCode, fsCode)
    program.use()

    drawCount = setupParamyd(program.programId, 2)

    glEnable(GL_DEPTH_TEST)
    glEnable(GL_CULL_FACE)


def update(dt, time):
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    # Camera
    camRotX_local = np.radians(25.0)
    camRotY_local = np.radians(-7.0)
    camRadius_local = 100.0

    mProjection = Matrix.makePerspective()
    invCamera = (
        Matrix.makeTranslation(0, 0, -camRadius_local) @
        Matrix.makeRotationX(camRotX_local) @
        Matrix.makeRotationY(camRotY_local)
    )
    program.setUniformMat4("mProjView", mProjection @ invCamera)

    # Camera world position
    camX = camRadius_local * np.sin(camRotY_local)
    camZ = camRadius_local * np.cos(camRotY_local)
    camPos = np.array([camX, 0.0, camZ])

    program.setUniformVec4("uLightPos", (0.0, 0.0, 0.0, 1.0))
    program.setUniformVec4("uViewPos", (camPos[0], camPos[1], camPos[2], 1.0))

    angle = time

    # Sun
    sun_model = (
        Matrix.makeRotationY(time * 0.2) @
        Matrix.makeScale(4.0)
    )
    draw_body(program, sun_model, (1.0, 1.0, 0.6, 1.0), drawCount)

    # Planets
    planet1_model = planet_model(angle, 16, 2, time, 2.0, EARTH_TILT)
    draw_body(program, planet1_model, (1.0, 0.3, 0.0, 1.0), drawCount)

    planet2_model = planet_model(angle, 8, 3, time * 1.5, 1.0, EARTH_TILT)
    draw_body(program, planet2_model, (1.0, 0.0, 0.0, 1.0), drawCount)

    planet3_model = planet_model(angle, 50, 3, time * 0.7, 4.0, EARTH_TILT)
    draw_body(program, planet3_model, (0.0, 0.0, 1.0, 1.0), drawCount)

    parent_model = planet_model(angle, 32, 1, time, 3.0, EARTH_TILT)
    draw_body(program, parent_model, (0.2, 0.6, 0.9, 1.0), drawCount)

    # moon
    child_local = (
        Matrix.makeRotationZ(np.radians(6.7)) @
        Matrix.makeRotationY(time * 2) @
        Matrix.makeTranslation(1.5, 0, 0) @
        Matrix.makeScale(0.3)
    )
    child_model = parent_model @ child_local
    draw_body(program, child_model, (1.0, 1.0, 1.0, 1.0), drawCount)


run("2DT904 Solar System", init, update)
