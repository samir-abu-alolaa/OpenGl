from OpenGL.GL import *
import numpy as np


def setupParamyd(programId, scale=1.0):
    posAttrLocation = glGetAttribLocation(programId, "aPos")
    normAttrLocation = glGetAttribLocation(programId, "aNormal")

    vao = glGenVertexArrays(1)
    glBindVertexArray(vao)

    import numpy as np

    # Unit pyramid
    A = np.array([-0.5, 0, -np.sqrt(3)/6])
    B = np.array([0.5, 0, -np.sqrt(3)/6])
    C = np.array([0, 0, np.sqrt(3)/3])
    D = np.array([0, 1, 0])
    
    A *= scale
    B *= scale
    C *= scale
    D *= scale

    def face_normal(v0, v1, v2):
        n = np.cross(v1 - v0, v2 - v0)
        return n / np.linalg.norm(n)

    # Faces
    faces = [
        (A, B, C), 
        (A, D, B),
        (B, D, C),
        (C, D, A)
    ]

    vertex_data = []

    for v0, v1, v2 in faces:
        n = face_normal(v0, v1, v2)
        for v in (v0, v1, v2):
            vertex_data.extend(v)
            vertex_data.extend(n)

    vertex_data = np.array(vertex_data, dtype=np.float32)

    vbo = glGenBuffers(1)
    glBindBuffer(GL_ARRAY_BUFFER, vbo)
    glBufferData(GL_ARRAY_BUFFER, vertex_data, GL_STATIC_DRAW)

    stride = 6 * 4 

    glVertexAttribPointer(posAttrLocation, 3, GL_FLOAT, False, stride, ctypes.c_void_p(0))
    glEnableVertexAttribArray(posAttrLocation)

    glVertexAttribPointer(normAttrLocation, 3, GL_FLOAT, False, stride, ctypes.c_void_p(12))
    glEnableVertexAttribArray(normAttrLocation)

    return len(vertex_data) // 6

