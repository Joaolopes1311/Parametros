"""Crie uma função chamada calcular_area_retangulo que aceite dois parâmetros:
base e altura, ambos com valores padrão iguais a 1. A função deve retornar a área
do retângulo."""


def calcular_area_retangulo(base:int=1, altura:int=1) -> int:
    """Calcula e retorna a área de um retângulo"""
    return base * altura


base = int(input('Base: '))
altura = int(input('Altura: '))

# utiliza valores default da função
area = calcular_area_retangulo()
print(f'Area do retangulo: {area}')

# utiliza valores informados pelo usuário
area = calcular_area_retangulo(base, altura)
print(f'Area do retangulo: {area}')

