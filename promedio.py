def calcular_promedio(numeros):
    """
    Calcula el promedio aritmético de una lista de números.

    Parámetros:
        numeros (list): Lista de números (int o float).

    Retorna:
        float: El promedio de los números.

    Excepciones:
        ValueError: Si la lista está vacía.

    Ejemplo:
        >>> calcular_promedio([10, 20, 30])
        20.0
    """
    if not numeros:
        raise ValueError("La lista no puede estar vacía para calcular el promedio.")
    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    print(calcular_promedio([10, 20, 30]))
    print(calcular_promedio([1, 2, 3, 4]))