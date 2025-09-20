# process.py
from prettytable import PrettyTable
from table import getInitTable

class Process:  # Classe que representa um processo.
    def __init__(self, t, n):
        self.time = int(t)  # Tempo restante para execução
        self.pid = n  # Identificador do processo
        self.end = 0  # Tempo de término do processo
        self.duration = int(t)  # Duração original do processo

def round_robin(processList, plotList):  # Executa o algoritmo Round Robin nos processos.
    quantum = 2  # Tempo de quantum para cada processo
    space = 0  # Tempo atual de execução
    
    while (len(processList) > 0):
        print("\nestado atual:")
        print(getInitTable(processList))
        
        p = processList.pop(0)  # Remove o primeiro processo da lista
        p.time -= quantum  # Reduz o tempo restante pelo quantum
        
        print("\n\noperação realizada")
        print(f"{space}-{space + quantum} -> {"process-" + str(p.pid)}")
        space += quantum  # Atualiza o tempo atual
                    
        if p.time < 0:
            p.time = 0  # Se o tempo for negativo, ajusta para zero
        
        if (len(processList) >= 1 and p.time > 0):  # Se ainda houver tempo restante, coloca o processo de volta na fila
            processList.append(p)
        else: 
            p.end = space  # Registra o tempo de término
            plotList.append(p)  # Adiciona o processo à lista de finalizados
            
    print("\n------- FIM DE EXECUÇÃO -------\n\n")
