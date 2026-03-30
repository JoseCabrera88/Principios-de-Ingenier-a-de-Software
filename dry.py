def calcular_promedio(numeros):
    if not numeros:
        return 0
    return sum(numeros) / len(numeros)

notas_matematicas = [85, 90, 78]
notas_historia = [92, 88, 95]

print(f"Promedio matemáticas: {calcular_promedio(notas_matematicas)}")
print(f"Promedio historia: {calcular_promedio(notas_historia)}")