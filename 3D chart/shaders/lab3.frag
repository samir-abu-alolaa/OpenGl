#version 330 core

in vec3 normal;
in vec3 worldPos;
in float vHeight;

out vec4 fragColor;

uniform vec4 lightPos;
uniform vec4 viewPos;

void main()
{
    // Phong lighting
    vec3 N = normalize(normal);
    vec3 L = normalize(lightPos.xyz - worldPos);
    vec3 V = normalize(viewPos.xyz - worldPos);

    // diffuse
    float diff = max(dot(N, L), 0.0);

    // Gradient by height
    vec3 lowColor  = vec3(0.19, 0.32, 0.93);  
    vec3 highColor = vec3(0.94, 0.22, 0.22);  
    float t = clamp(vHeight / 12.0, 0.0, 1.0);
    vec3 baseColor = mix(lowColor, highColor, t);

    // final color
    vec3 ambient = 0.3 * baseColor;
    vec3 diffuse = diff * baseColor;

    vec3 finalColor = ambient + diffuse;

    fragColor = vec4(finalColor, 1.0);
}
