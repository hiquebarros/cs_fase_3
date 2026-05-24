# Sistema Inteligente da Colônia Aurora Siger — Fase 3

Sistema integrado em Python que organiza dados da colônia, prevê geração eólica, analisa energia e toma decisões automáticas com regras lógicas.

## Conceitos utilizados

- **Tabela hash** (`estruturas.py`): armazenamento chave-valor dos sensores
- **Dicionários hierárquicos** (`dados.py`): subsistemas da colônia (energético → solar/eólico)
- **Listas** (`dados.py`, `previsao.py`): histórico de vento e energia eólica
- **Álgebra booleana** (`decisao.py`): predicados combinados com `and`/`or`
- **Regressão linear simples** (`previsao.py`): mínimos quadrados manual

## Estrutura do projeto

```
fase3/
├── main.py        # Orquestração e demonstração
├── dados.py       # Organização de dados (hash + hierarquia)
├── estruturas.py  # HashTable
├── decisao.py     # Regras lógicas e priorização
├── previsao.py    # Regressão linear
├── energia.py     # Análise geração vs consumo
└── README.md
```

## Como executar

```bash
cd fase3
python3 main.py
```

## Fluxo do sistema

```
Entrada (sensores) → Tabela hash + Hierarquia → Previsão → Análise de energia → Decisões
```

## Exemplos de entrada e saída

### Decisão automática

```
Entrada:  energia = 40, consumo = 70
Saída:    ALERTA: reduzir consumo
          AÇÃO: ativar modo economia
```

### Previsão eólica (regressão)

```
Entrada:  vento = 11  (histórico: vento=[8,10,12], energia=[20,25,30])
Saída:    previsão de energia ≈ 27
```

### Análise de energia

```
Entrada:  geração = 40, consumo = 70
Saída:    ALERTA: consumo maior que geração

Entrada:  geração = 80, consumo = 30
Saída:    SUGESTÃO: armazenar energia excedente
```

## Hierarquia de subsistemas (dict aninhado)

```
sistema_energetico
├── solar
└── eolico
sistema_ambiental
├── clima
└── operacional
```
