#version 330 core

uniform mat4 mModel;
uniform mat4 mProjView;

layout (location = 0) in vec3 position;
layout (location = 1) in vec3 vertexNormal;

out vec3 normal;
out vec3 worldPos;
out float vHeight;

void main()
{
    vec4 world = mModel * vec4(position, 1.0);
    gl_Position = mProjView * world;

    normal = normalize(mat3(mModel) * vertexNormal);
    worldPos = world.xyz;
    vHeight = world.y; // pass height for gradient
}
