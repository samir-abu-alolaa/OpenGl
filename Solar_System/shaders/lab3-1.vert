#version 330 core

layout (location = 0) in vec3 aPos;
layout (location = 1) in vec3 aNormal;

uniform mat4 mProjView;
uniform mat4 mModel;

out vec4 vWorldPos;
out vec4 vNormal;

void main()
{
    vec4 worldPos = mModel * vec4(aPos, 1.0);
    vWorldPos = worldPos;

    vNormal = vec4(mat3(transpose(inverse(mModel))) * aNormal, 0.0);

    gl_Position = mProjView * worldPos;
}
