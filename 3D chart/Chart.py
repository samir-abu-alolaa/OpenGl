from OpenGL.GL import *
from matrix import Matrix
from app import run, readFile
from glslprogram import Program
from meshes import *
import math
import pygame

vsCode = readFile('./shaders/lab3-1.vert')
fsCode = readFile('./shaders/lab3.frag')

camRotX = 25.0
camRotY = -7.0
camRadius = 20.0

camTarget = (0.0, 10.0, 0.0) 


animate = False
animTime = 0.0
ANIM_DURATION = 2.5

def init():
    global bars, program, data_lst

    glEnable(GL_DEPTH_TEST)

    program = Program(vsCode, fsCode)
    program.use()

    bars = []
    data_lst = preparePointsForChart()

    for (x, y, z) in data_lst:
        vao, count = setupBar(program.programId, x, y * 9 , z)
        bars.append((vao, count))

def render(dt, time):
    global camRotX, camRotY, camRadius
    global animate, animTime

    keys = pygame.key.get_pressed()

    # Camera rotation
    if keys[pygame.K_LEFT]:
        camRotY -= 5 * dt
    if keys[pygame.K_RIGHT]:
        camRotY += 5 * dt

    # Camera zoom
    if keys[pygame.K_UP]:
        camRadius -= 10 * dt   # closer
    if keys[pygame.K_DOWN]:
        camRadius += 10 * dt   # farther

    # Clamp zoom distance
    camRadius = max(5.0, min(25.0, camRadius))

    # Clamp vertical rotation
    camRotX = max(10.0, min(80.0, camRotX))

    # Start animation
    if keys[pygame.K_SPACE] and not animate:
        animate = True
        animTime = 0.0

    if animate:
        animTime += dt

    t = min(animTime / ANIM_DURATION, 1.0)
    t = t * t * (3 - 2 * t)   # smoothstep

    # Camera matrices
    mProjection = Matrix.makePerspective(90)

    invCameraPos = (
        Matrix.makeTranslation(0, -7, -camRadius) @
        Matrix.makeRotationX(camRotX) @
        Matrix.makeRotationY(-camRotY) @
        Matrix.makeTranslation(-camTarget[0], -camTarget[1], -camTarget[2])
    )

    mProjView = mProjection @ invCameraPos
    program.setUniformMat4('mProjView', mProjView)

    # Render
    glClearColor(0.1, 0.1, 0.1, 1.0) # Grey background
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    mModel = (
        Matrix.makeTranslation(0, t * 6.0, 0) @
        Matrix.makeScale(t)
    )
    program.setUniformMat4('mModel', mModel)

    # Camera position for lighting
    cameraPos = (0.0, -7.0, camRadius)
    lightPos = (5.0, 100.0, 100.0)

    program.setUniformVec4("lightPos", (*lightPos, 1.0))
    program.setUniformVec4("viewPos", (*cameraPos, 1.0))

    for vao, count in bars:
        glBindVertexArray(vao)
        glDrawArrays(GL_TRIANGLES, 0, count)



run("2DT904 - Animated 3D Chart with Gradient", init, render)
