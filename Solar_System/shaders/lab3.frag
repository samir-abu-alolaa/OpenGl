#version 330 core

in vec4 vWorldPos;
in vec4 vNormal;

out vec4 FragColor;

uniform vec4 uColor;     // object color
uniform vec4 uLightPos;  // light position
uniform vec4 uViewPos;   // camera position

void main()
{
    // Normalize vectors
    vec3 N = normalize(vNormal.xyz);
    vec3 L = normalize(uLightPos.xyz - vWorldPos.xyz);
    vec3 V = normalize(uViewPos.xyz - vWorldPos.xyz);

    // Ambient
    float ambientStrength = 0.2;
    vec3 ambient = ambientStrength * uColor.rgb;

    // Diffuse
    float diff = max(dot(N, L), 0.0);
    vec3 diffuse = diff * uColor.rgb;

    // Specular
    vec3 R = reflect(-L, N);
    float spec = pow(max(dot(V, R), 0.0), 16.0);  // shininess
    vec3 specular = vec3(0.5) * spec;

    // Final color
    vec3 color = ambient + diffuse + specular;
    FragColor = vec4(color, uColor.a);
}
