from OpenGL.GL import *
import numpy as np
import math

def setupBar(programId, x, height, z):
    vao = glGenVertexArrays(1)
    glBindVertexArray(vao)

    size = 0.6
    offset = (1 - size) / 2.0

    x0 = x + offset
    x1 = x + offset + size
    z0 = z + offset
    z1 = z + offset + size
    y = height

    vertices = [
        # FRONT (0,0,-1)
        x0,0,z0,  0,0,-1,  x1,0,z0,  0,0,-1,  x1,y,z0,  0,0,-1,
        x0,0,z0,  0,0,-1,  x1,y,z0,  0,0,-1,  x0,y,z0,  0,0,-1,

        # BACK (0,0,1)
        x0,0,z1,  0,0,1,   x1,0,z1,  0,0,1,   x1,y,z1,  0,0,1,
        x0,0,z1,  0,0,1,   x1,y,z1,  0,0,1,   x0,y,z1,  0,0,1,

        # RIGHT (1,0,0)
        x1,0,z0,  1,0,0,   x1,0,z1,  1,0,0,   x1,y,z1,  1,0,0,
        x1,0,z0,  1,0,0,   x1,y,z1,  1,0,0,   x1,y,z0,  1,0,0,

        # LEFT (-1,0,0)
        x0,0,z0, -1,0,0,   x0,0,z1, -1,0,0,   x0,y,z1, -1,0,0,
        x0,0,z0, -1,0,0,   x0,y,z1, -1,0,0,   x0,y,z0, -1,0,0,

        # TOP (0,1,0)
        x0,y,z0,  0,1,0,   x0,y,z1,  0,1,0,   x1,y,z1,  0,1,0,
        x0,y,z0,  0,1,0,   x1,y,z1,  0,1,0,   x1,y,z0,  0,1,0,

        # BOTTOM (0,-1,0)
        x0,0,z0,  0,-1,0,  x1,0,z1,  0,-1,0,  x0,0,z1,  0,-1,0,
        x0,0,z0,  0,-1,0,  x1,0,z0,  0,-1,0,  x1,0,z1,  0,-1,0,
    ]

    vertices = np.array(vertices, dtype=np.float32)

    vbo = glGenBuffers(1)
    glBindBuffer(GL_ARRAY_BUFFER, vbo)
    glBufferData(GL_ARRAY_BUFFER, vertices.nbytes, vertices, GL_STATIC_DRAW)

    stride = 6 * 4  # 6 floats (pos+normal)

    # position → location 0
    glEnableVertexAttribArray(0)
    glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, stride, ctypes.c_void_p(0))

    # normal → location 1
    glEnableVertexAttribArray(1)
    glVertexAttribPointer(1, 3, GL_FLOAT, GL_FALSE, stride, ctypes.c_void_p(12))

    glBindVertexArray(0)

    return vao, len(vertices) // 6


def data(x, z): 
    value = math.sin(0.5 + math.sqrt((x+z)*(x+z) + (z+0.7)*(z+0.7)*16) / 1.4) 
    value = (1 + value) / 2 
    value = value * (1 - abs(x) / 12) 
    return value

def preparePointsForChart():
    points = []   # This will contain (x, y, z)

    for x in range(-9, 10):      
        for z in range(-1, 2): 
            y = data(x, z)
            points.append((x, y, z))

    return points
