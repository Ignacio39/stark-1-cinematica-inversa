# Proyecto Stark-1
## Descripción del Brazo Robótico

### Función pedir y comprobar:
***
**Esta función pide ingresar los valores de (l1, l2, x, y), en base a los datos proporcionados, se calcula la distancia y se corrobora que el brazo robotico llegue al punto(x, y) en caso de no llegar, muestra un mensaje de error, describiendo si el punto esta fuera del radio maximo o dentro del radio minimo de trabajo, si el punto se encuentra dentro del area de trabajo, la función devuelve(True, l1, l2, x, y) para continuar con el codigo. Use abs(l1 - l2) para calcular el radio minimo por que es el limite donde el brazo choca con su propio eje**
***

### Función cos_q2:
***
**Esta función usa la *ley del coseno* para encontrar el angulo del codo q2, basicamente forma un triangulo entre los dos brazos y la distancia al objetivo, el resultado que devuelve es un numero(el coseno) que le dice al resto del programa que tan abierto o cerrado debe estar el brazo, si el resultado de esta función devuelve un numero que no esta entre 1 y -1 el programa se da cuenta de que el triangulo es imposible de cerrar por lo cual muestra un error y finaliza la ejecución del codigo, use valor absoluto para que, no importa cual brazo sea mas largo, el resultado sea siempre positivo, por que cualquier distancia seria mas grande que un numero negativo.Elegi atan2 por que atan se puede confundir con los signos o fallar si el brazo esta vertical, atan2 mira el signo del seno y el coseno para saber exactamente en que posición esta el brazo sin errores. En mi codigo el uso de atan2 ya hace el trabajo de pi - beta automaticamente, no hace falta restarlo a mano por que la funcion ya entiende que q2 es el ángulo exterior que realmente mueve el motor**
***
### Función codo:
***
**Esta función ejecuta el movimiento final, primero pide al usuario elegir entre *codo arriba* o *codo abajo*, calcula los ángulos *q2* y *q1* en grados, antes de retornar cualquier valor, chequea que los ángulos no superen los limites fisicos (entre 120 y -120 para q1) y (95 y -95 para q2), si todo esta dentro de esos rangos, muestra los ángulos finales, si no, bloquea los motores. El signo del seno cambia segun la configuración del codo, ya que para que el codo quede arriba el signo tiene que ser negativo, y para que quede codo abajo, tiene que ser positivo**
***
### Tecnologias y librerias:
***
1. **Lenguaje: Python 3**
2. **Libreria Math: Utilizada para operaciones como *sqrt* (raíz cuadrada), *acos* o *atan2* (trigonometria), *degrees* (conversion de radianes a grados), *abs* (para obtener valor absoluto de una variable)**
3. **Manejo de tipos: Se implemento el uso de *float* en todas las entradas para garantizar la precisión milimetrica**
***
### Aprendizaje:
***
**Al principio pensaba que era solo aplicar formulas, pero me di cuenta de que programar un robot es anticiparse a los problemas fisicos, lo que mas me costo entender fue como evitar que el brazo intente atravesarse a si mismo y ahi fue donde aprendi la importancia de validar el radio minimo y los limites de los grados**