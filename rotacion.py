import numpy as np

def rot_x(x, y, z, theta):
    """
    Rota un punto de coordenadas (x, y, z) alrededor del eje X.

    Parametros:
        x (float): Coordenada x del punto.
        y (float): Coordenada y del punto.
        z (float): Coordenada z del punto.
        theta (float): Ángulo de rotación en radianes.

    Returns:
        numpy.array: Un arreglo de numpy con las nuevas coordenadas (x', y', z') del punto rotado.
    """
    # 1. Convertir las coordenadas de entrada a un vector numpy
    p = np.array([x, y, z])

    # 2. Definir la matriz de rotación en el eje X
    Rx = np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta), np.cos(theta)]
    ])

    # 3. Calcular el vector rotado mediante producto matricial
    p_rotado = np.dot(Rx, p)
    
    return p_rotado

def rot_y(x, y, z, theta):
    """
    Rota un punto de coordenadas (x, y, z) alrededor del eje Y.

    Parametros:
        x (float): Coordenada x del punto.
        y (float): Coordenada y del punto.
        z (float): Coordenada z del punto.
        theta (float): Ángulo de rotación en radianes.

    Returns:
        numpy.array: Un arreglo de numpy con las nuevas coordenadas (x', y', z') del punto rotado.
    """
    # 1. Convertir las coordenadas de entrada a un vector numpy
    p = np.array([x, y, z])
    
    # 2. Definir la matriz de rotación en el eje Y
    Ry = np.array([
        [np.cos(theta), 0, np.sin(theta)],
        [0, 1, 0],
        [-np.sin(theta), 0, np.cos(theta)]
    ])
    
    # 3. Calcular el vector rotado mediante producto matricial
    p_rotado = np.dot(Ry, p)
    
    return p_rotado

def rot_z(x, y, z, theta):
    """
    Rota un punto de coordenadas (x, y, z) alrededor del eje Z.

    Parametros:
        x (float): Coordenada x del punto.
        y (float): Coordenada y del punto.
        z (float): Coordenada z del punto.
        theta (float): Ángulo de rotación en radianes.

    Returns:
        numpy.array: Un arreglo de numpy con las nuevas coordenadas (x', y', z') del punto rotado.
    """
    # 1. Convertir las coordenadas de entrada a un vector numpy
    p = np.array([x, y, z])
    
    # 2. Definir la matriz de rotación en el eje Z
    Rz = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta), np.cos(theta), 0],
        [0, 0, 1]
    ])
    
    # 3. Calcular el vector rotado mediante producto matricial
    p_rotado = np.dot(Rz, p)
    
    return p_rotado


def rotar(x, y, z, theta, axis):
    """
    Rota un punto de coordenadas (x, y, z) alrededor de un eje especificado ('x', 'y' o 'z').

    Parametros:
        x (float): Coordenada x del punto a rotar.
        y (float): Coordenada y del punto a rotar.
        z (float): Coordenada z del punto a rotar.
        theta (float): Ángulo de rotación en radianes.
        axis (str): Eje de rotación; puede tomar el valor 'x', 'y' o 'z'.

    Returns:
        numpy.array: Un arreglo de numpy con las nuevas coordenadas (x', y', z') del punto rotado.
    """
    axis = axis.lower()
    if axis == 'x':
        return rot_x(x, y, z, theta)
    elif axis == 'y':
        return rot_y(x, y, z, theta)
    elif axis == 'z':
        return rot_z(x, y, z, theta)
    else:
        # Opcional: manejar un eje no válido
        raise ValueError("El eje de rotación debe ser 'x', 'y' o 'z'")

# --- Ejemplo de Uso ---

# Definimos un punto inicial y un ángulo de rotación
# Rotaremos el punto (0, 1, 0) un ángulo de 90 grados (pi/2 radianes)
punto_x = 0.0
punto_y = 1.0
punto_z = 0.0
angulo_rad = np.pi / 2 # 90 grados

# Rotación alrededor del eje X
# Esperado: (0, 0, 1)
punto_rotado_x = rot_x(punto_x, punto_y, punto_z, angulo_rad)
print(f"Punto original: ({punto_x}, {punto_y}, {punto_z})")
print(f"Punto rotado 90 grados en X: {np.round(punto_rotado_x, 5)}") # Se redondea para evitar errores de precisión
print("-" * 20)

# Rotación alrededor del eje Y (usando la función 'rotar')
# El punto (0, 1, 0) está sobre el eje Y, por lo que no debería cambiar.
punto_rotado_y = rotar(punto_x, punto_y, punto_z, angulo_rad, axis='y')
print(f"Punto original: ({punto_x}, {punto_y}, {punto_z})")
print(f"Punto rotado 90 grados en Y: {np.round(punto_rotado_y, 5)}")
print("-" * 20)

# Rotación alrededor del eje Z
# Esperado: (-1, 0, 0)
punto_rotado_z = rot_z(punto_x, punto_y, punto_z, angulo_rad)
print(f"Punto original: ({punto_x}, {punto_y}, {punto_z})")
print(f"Punto rotado 90 grados en Z: {np.round(punto_rotado_z, 5)}")
print("-" * 20)