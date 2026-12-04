# Ejercicios de consola (referencia histórica)

Fragmentos de la antigua plantilla de consola. No están integrados en la aplicación Flask actual. Se mantienen como referencia de ejercicios de introducción a Python.

## 1. Saludo por nombre

```python
nombre = input("¿Cuál es tu nombre? ")
print("Hola, " + nombre + "!")
```

Ejecución: `python app.py` (en la versión original).

## 2. Área de un círculo

```python
import math

radio = float(input("Ingrese el radio del círculo: "))
area = math.pi * radio**2
print("El área del círculo es:", area)
```

## 3. Promedio de tres números

```python
num1 = float(input("Ingrese el primer número: "))
num2 = float(input("Ingrese el segundo número: "))
num3 = float(input("Ingrese el tercer número: "))

promedio = (num1 + num2 + num3) / 3
print("El promedio de los tres números es:", promedio)
```

## 4. Sueldo mensual

```python
horas_trabajadas = int(input("Ingrese el número de horas trabajadas: "))
costo_por_hora = float(input("Ingrese el costo por hora: "))

sueldo_mensual = horas_trabajadas * costo_por_hora
print("El sueldo mensual del trabajador es:", sueldo_mensual)
```

## 5. Limpiar pantalla

```python
import os


def limpiar_pantalla():
    if os.name == "nt":  # Windows
        os.system("cls")
    else:  # Linux y macOS
        os.system("clear")
```

## 6. Impuesto sobre la renta

```python
sueldo = float(input("Ingrese el sueldo del trabajador: "))
if sueldo > 3000:
    print("La persona debe abonar impuesto sobre la renta")
else:
    print("La persona no debe abonar impuesto sobre la renta")
```

## 7. Mayor de dos números

```python
num1 = float(input("Ingrese el primer número: "))
num2 = float(input("Ingrese el segundo número: "))

if num1 > num2:
    print("El mayor de los dos números es:", num1)
else:
    print("El mayor de los dos números es:", num2)
```

## 8. Promedio de tres notas

```python
nota1 = float(input("Ingrese la primera nota: "))
nota2 = float(input("Ingrese la segunda nota: "))
nota3 = float(input("Ingrese la tercera nota: "))

promedio = (nota1 + nota2 + nota3) / 3
if promedio >= 7:
    print("Promocionado:", promedio)
elif promedio >= 4:
    print("Regular:", promedio)
else:
    print("Reprobado:", promedio)
```
