# table.py
from prettytable import PrettyTable

def getInitTable(processList):  # Gera uma tabela inicial com os processos e suas durações.
    table = PrettyTable()
    fields = ["PROCESS"]
    row = ["TIMES"]
    
    for p in processList:
        fields.append("process-" + str(p.pid))
        row.append(str(p.time))
        
    table.field_names = fields
    table.add_row(row)
    
    return table

def getFinalTable(plotList):  # Gera uma tabela final com detalhes dos processos finalizados e suas métricas.
    table = PrettyTable()
    table.field_names = ["Pid", "Instante de Chegada", "Duração", "Término", "Turnaround Time", "Wait Time"]
    details = PrettyTable()
    details.field_names = ["Tempo Médio de Resposta", "Tempo Médio de Espera"]
    
    count = 0
    response = 0
    wait = 0
    
    for p in plotList:
        row = [str(p.pid), "0", str(p.duration), str(p.end), str(p.end), str(p.end - p.duration)]
        table.add_row(row)
        response += p.end
        wait += p.end - p.duration
        count += 1
    
    # Cálculo das médias
    details.add_row([str(response / count), str(wait / count)])
    
    return f"{table}\n{details}"
