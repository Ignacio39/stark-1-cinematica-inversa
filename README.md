🚀 Proyecto Stark-1
Simulador de Cinemática Inversa para un Brazo Robótico 2DOF

Proyecto desarrollado en Python como parte de un desafío académico de la Tecnicatura en Robótica con orientación en IA.

El objetivo del sistema es calcular los ángulos articulares de un brazo robótico de 2 grados de libertad (2DOF) utilizando cinemática inversa, permitiendo alcanzar una coordenada objetivo (x, y) mientras se respetan límites físicos y de seguridad.

⚙️ Características
Cálculo de cinemática inversa
Configuración:
Codo arriba
Codo abajo
Validación de:
Alcance máximo
Alcance mínimo
Límites articulares
Manejo de errores y bloqueos de seguridad
Interfaz por consola con mensajes descriptivos
Documentación técnica en Markdown
🧠 Tecnologías utilizadas
Python 3
Librería math

Funciones utilizadas:

sqrt()
atan2()
degrees()
abs()
📐 Conceptos aplicados

Este proyecto implementa conceptos fundamentales de robótica y matemáticas aplicadas:

Cinemática inversa
Ley del coseno
Trigonometría
Sistemas de coordenadas
Validación de restricciones físicas
Manejo de configuraciones articulares
🔒 Protocolos de seguridad implementados

El sistema bloquea movimientos peligrosos cuando:

El punto objetivo está fuera del área de trabajo
El punto está demasiado cerca del origen
Los ángulos exceden límites físicos del brazo
Límites articulares
Articulación	Rango permitido
q1	-120° a 120°
q2	-95° a 95°
▶️ Cómo ejecutar el proyecto
1. Clonar el repositorio
git clone https://github.com/TU-USUARIO/stark-1-inverse-kinematics.git
2. Entrar al directorio
cd stark-1-inverse-kinematics
3. Ejecutar el programa
python3 desafio1.py

💻 Ejemplo de uso
Ingrese la longitud del brazo 1: 10
Ingrese la longitud del brazo 2: 8
Ingrese la coordenada x del punto objetivo: 12
Ingrese la coordenada y del punto objetivo: 4
Configuración = codo arriba

Resultado:

Ángulo q1: 57.65°
Ángulo q2: -91.43°


📁 Estructura del proyecto
📦 stark-1-inverse-kinematics
 ┣ 📜 desafio1.py
 ┣ 📜 Documentacion.md
 ┗ 📜 README.md
📖 Documentación técnica

El archivo Documentacion.md incluye:

Explicación lógica del programa
Justificación matemática
Análisis de funciones
Reflexión sobre el proceso de aprendizaje
🧩 Aprendizajes obtenidos

Durante el desarrollo de este proyecto aprendí que programar un robot no consiste solamente en aplicar fórmulas matemáticas, sino también en anticipar restricciones físicas y problemas mecánicos reales.

Uno de los mayores desafíos fue comprender cómo evitar configuraciones imposibles o peligrosas para el brazo robótico, especialmente al validar radios mínimos y límites articulares.

👨‍💻 Autor

Ignacio Ravelli

Estudiante de Técnicatura en Robótica con orientacion en Inteligencia Artificial.
