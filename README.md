# Algoritmo Genético para Empacotamento de Caixas em Contêiner

Este projeto implementa um **Algoritmo Genético (AG)** para resolver o problema de empacotamento de caixas em um contêiner 3D, buscando **maximizar a utilização do volume** disponível.

## Funcionamento

### Representação do Cromossomo
- Cada cromossomo é uma **permutação de índices** das caixas viáveis.

### Operadores Genéticos
- **Seleção de parentes: tournament selection**
  
- **Crossover: Order Crossover**

- **Mutação: Inversion Mutation**

- **Seleção dos sobreviventes: Fitness Based Selection**


### Avaliação de Fitness
- O fitness é calculado como:   

    $f = \frac{V_{\text{ocupado}}}{V_{c}} = \frac{\sum_{i=1}^{n} (L_i \cdot W_i \cdot H_i)}{L_c \cdot W_c \cdot H_c}$
​​
- Ou seja, a fração do volume do contêiner preenchida pelas caixas.

### Critério de Parada
- O algoritmo roda por um número fixo de gerações (`GENERATIONS`).

---

## Visualização
- O programa plota a evolução do melhor fitness ao longo das gerações.
- Também mostra graficamente o contêiner final com as caixas empacotadas.

---

## Parâmetros
No `main.py`, você pode ajustar:
- `POP_SIZE` → tamanho da população
- `GENERATIONS` → número de gerações
- `MUT_RATE` → taxa de mutação
- `TOURNAMENT_SIZE` → tamanho do torneio para seleção
- `LENGTH, WIDTH, HEIGHT` → dimensões do contêiner
- `BOXES` → Nome do arquivo que contem as caixas a serem empacotadas (box_data.csv ou box_data_old.csv estão disponiveis no diretorio)

## Como Executar
### 1. Clone este repositório:
```
git clone https://github.com/seuusuario/packing-ga.git
cd packing-ga
```


### 2. Criar e ativar um ambiente virtual
No Linux/macOS:
```
python3 -m venv venv
source venv/bin/activate
```

No Windows (PowerShell):
```
python -m venv venv
.\venv\Scripts\activate
```

### 3. Instale dependências:
```
pip install -r requirements.txt
```

### 4. Execute:
```
python main.py
```

