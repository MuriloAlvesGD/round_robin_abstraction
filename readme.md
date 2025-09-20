# Projeto de Demonstração do algoritmo Round-Robin (Python)

## Algoritmo Round Robin

### Definição
O algoritmo Round Robin (RR) é um método de escalonamento de processos em sistemas operacionais. Ele é projetado para gerenciar a execução de processos de forma justa e eficiente, garantindo que todos os processos tenham a oportunidade de serem executados em um tempo razoável.

### Funcionamento Geral
1. **Fila de Prontos**: Todos os processos prontos para execução são colocados em uma fila circular.
2. **Tempo de Quantum**: Cada processo recebe uma quantidade fixa de tempo chamada "quantum" para ser executado.
3. **Execução**:
   - O primeiro processo na fila é executado por um tempo igual ao quantum.
   - Se o processo não terminar dentro desse tempo, ele é interrompido e colocado no final da fila.
   - O próximo processo na fila é então selecionado para execução.
4. **Repetição**: Esse ciclo continua até que todos os processos sejam concluídos.

### Características

#### Justiça
- O algoritmo Round Robin é considerado justo, pois todos os processos têm a mesma prioridade e recebem oportunidades iguais de execução. Isso evita que processos de longa duração monopolizem a CPU.

#### Tempo de Resposta
- O tempo de resposta pode ser afetado pelo tamanho do quantum. Um quantum muito pequeno pode levar a um aumento na sobrecarga de contexto, enquanto um quantum muito grande pode resultar em tempos de espera mais longos para processos interativos.

#### Preempção
- O Round Robin é um algoritmo preemptivo, o que significa que um processo pode ser interrompido antes de sua conclusão para dar lugar a outro processo. Isso permite que o sistema responda rapidamente a processos interativos, melhorando a experiência do usuário.

---
## Funcionamento do Simulador

### 1. Inserção de Processos

- **Entrada de Dados**: O programa, através do arquivo `main.py`, solicita ao usuário o número de processos que deseja adicionar.
- **Duração dos Processos**: Para cada processo, o usuário deve inserir a duração **(tempo de execução)** do processo.
- **Criação de Objetos**: Cada processo é representado por uma instância da classe `Process` (definida em `process.py`), que armazena:
  - `time`: Tempo restante para a execução do processo.
  - `pid`: Identificador do processo.
  - `end`: Tempo em que o processo termina.
  - `duration`: Duração original do processo.

### 2. Execução dos Processos

- **Tabela Inicial**: O programa gera uma tabela inicial que mostra todos os processos e suas durações utilizando a função `getInitTable` do arquivo `table.py`.
- **Loop de Execução**:
  - O programa entra em um loop no arquivo `process.py` que continua enquanto houver processos na lista.
  - Em cada iteração, o estado atual da lista de processos é exibido.
  - O primeiro processo na fila é removido e seu tempo restante é reduzido pelo valor do quantum (neste caso, 2 unidades de tempo).
  - O intervalo de tempo em que o processo é executado é exibido.
  - Se o tempo restante do processo ainda for maior que zero após a execução do quantum, ele é adicionado de volta ao final da fila. Caso contrário, o tempo de término do processo é registrado e o processo é movido para `plotList` (lista de processos finalizados).

### 3. Finalização dos Processos

- **Tabela Final**: Após todos os processos serem executados, uma tabela final é gerada utilizando a função `getFinalTable` do arquivo `table.py`, mostrando:
  - PID do processo.
  - Instante de chegada (sempre 0 neste caso).
  - Duração original do processo.
  - Tempo de término do processo.
  - Turnaround Time (tempo total desde a chegada até a finalização).
  - Wait Time (tempo de espera do processo na fila).
- **Cálculo de Médias**: O programa também calcula e exibe o tempo médio de resposta e o tempo médio de espera para todos os processos.
