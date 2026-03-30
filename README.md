# Principios de Ingeniería de Software

Este repositorio contiene ejemplos en Python de tres principios fundamentales de la ingeniería de software: KISS, YAGNI y DRY.

## KISS (Keep It Simple, Stupid)

El principio KISS enfatiza la simplicidad en el diseño y la implementación. Mantén el código lo más simple posible, evitando complejidades innecesarias.

### Código en `kiss.py`

```python
def calcular_area(ancho, alto):
    return ancho * alto

print(calcular_area(5, 10))  # Salida: 50
```

**Explicación:** Esta función calcula el área de un rectángulo de manera directa y simple. No hay validaciones adicionales ni lógica compleja, solo lo esencial para resolver el problema.

## YAGNI (You Aren't Gonna Need It)

El principio YAGNI aconseja no implementar funcionalidades que no se necesitan actualmente. Evita agregar código "por si acaso" futuro.

### Código en `yagni.py`

```python
class Libro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor

    def mostrar_info(self):
        return f"Título: {self.titulo}, Autor: {self.autor}"

libro = Libro("1984", "George Orwell")
print(libro.mostrar_info())  # Salida: Título: 1984, Autor: George Orwell
```

**Explicación:** La clase `Libro` solo tiene los atributos y métodos necesarios para representar un libro básico. No se agregan métodos como `guardar_en_base_de_datos` o `calcular_precio` que podrían no ser necesarios.

## DRY (Don't Repeat Yourself)

El principio DRY promueve la reutilización de código, evitando la duplicación. Si encuentras código repetido, extráelo a una función o clase común.

### Código en `dry.py`

```python
def calcular_promedio(numeros):
    if not numeros:
        return 0
    return sum(numeros) / len(numeros)

notas_matematicas = [85, 90, 78]
notas_historia = [92, 88, 95]

print(f"Promedio matemáticas: {calcular_promedio(notas_matematicas)}")
print(f"Promedio historia: {calcular_promedio(notas_historia)}")
```

**Explicación:** En lugar de escribir código para calcular el promedio en múltiples lugares, se crea una función reutilizable `calcular_promedio`. Esto evita duplicación y facilita el mantenimiento.