# main.py
from process import Process, round_robin
from table import getInitTable, getFinalTable

processList = [] # Lista de processos que serão executados
plotList = [] # Lista de processos que já foram finalizados

def getInputs(processList):  # Obtém a entrada do usuário para a criação de processos.
    n = int(input("Quantos processos serão adicionados? -> "))
    for i in range(n):
        x = input(f"Digite a duração do processo-{i}: ")
        processList.append(Process(x, i))

# Execução do programa
getInputs(processList)  # Obtém entradas do usuário
table = getInitTable(processList)  # Gera a tabela inicial
print(table)  # Executa o algoritmo Round Robin
round_robin(processList, plotList)
print()
print(getFinalTable(plotList))  # Gera e imprime a tabela final
