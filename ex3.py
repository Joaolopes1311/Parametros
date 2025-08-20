"""Defina uma função chamada soma que aceite dois parâmetros numéricos (a e b) e
retorne a soma desses números. Utilize anotações de tipos para indicar que os
parâmetros e o retorno são do tipo float"""

def soma(a:float, b:float) -> float:
    """
    Realiza a soma de dois numeros.
    :param a: Primeiro numero
    :param b: Segundo numero
    :return: A soma dos valores de entrada da função
    """
    return a + b


a = float(input('Primeiro número: '))
b = float(input('Segundo número: '))
print(f'Resultado da soma {soma(a, b)}')
