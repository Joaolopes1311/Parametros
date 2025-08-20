"""Crie uma função que aceite um parâmetro nomeado itens que seja uma lista de
strings. A função deve imprimir cada item da lista em linhas separadas"""

def exibir_itens(itens:list=[]):
    itens.append(2)


lista = ['banana', 'maça', 'laranja']
exibir_itens()
print(lista)