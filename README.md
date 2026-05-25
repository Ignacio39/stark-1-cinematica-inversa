🚀 Proyecto Stark-1 - Cinemática Inversa

**Simulador de Cinemática Inversa para un Brazo Robótico 2DOF**

Proyecto desarrollado en Python como parte de un desafío académico de la Tecnicatura en Robótica con orientación en IA.

El objetivo del sistema es calcular los ángulos articulares de un brazo robótico de 2 grados de libertad (2DOF) utilizando cinemática inversa, permitiendo alcanzar una coordenada objetivo (x, y) mientras se respetan límites físicos y de seguridad.

## ⚙️ Características

- Cálculo de cinemática inversa
- Configuración: Codo arriba / Codo abajo
- Validación de:
  - Alcance máximo
  - Alcance mínimo
  - Límites articulares
- Manejo de errores y bloqueos de seguridad
- Interfaz por consola con mensajes descriptivos

## 🧠 Tecnologías utilizadas

- Python 3
- Librería `math`

## 📐 Conceptos aplicados

- Cinemática inversa
- Ley del coseno
- Trigonometría
- Sistemas de coordenadas
- Validación de restricciones físicas

## 🔒 Protocolos de seguridad

El sistema bloquea movimientos peligrosos cuando:
- El punto objetivo está fuera del área de trabajo
- El punto está demasiado cerca del origen
- Los ángulos exceden límites físicos del brazo

**Límites articulares:**

| Articulación | Rango permitido |
|--------------|-----------------|
| q1           | -120° a 120°    |
| q2           | -95° a 95°      |

## ▶️ Cómo ejecutar el proyecto

1. Clonar el repositorio
   ```bash
   git clone https://github.com/Ignacio39/stark-1-cinematica-inversa.git
   ```

2. Entrar al directorio
   ```bash
   cd stark-1-cinematica-inversa
   ```

3. Ejecutar el programa
   ```bash
   python3 desafio1.py
   ```

## 💻 Ejemplo de uso

```
Ingrese la longitud del brazo 1: 10
Ingrese la longitud del brazo 2: 8
Ingrese la coordenada x del punto objetivo: 12
Ingrese la coordenada y del punto objetivo: 4

Configuración = codo arriba

Resultado:
Ángulo q1: 57.65°
Ángulo q2: -91.43°
```

## 📁 Estructura del proyecto

```
stark-1-cinematica-inversa
├── desafio1.py
├── Documentacion.md
└── README.md
```

## 👨‍💻 Autor

**Ignacio Ravelli**  
Estudiante de Tecnicatura en Robótica con orientación en Inteligencia Artificial.
