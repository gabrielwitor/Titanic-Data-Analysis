# Exploração de dados 

## Dataset escolhido

Para essa atividade foi escolhido o Dataset do desastre do Titanic, disponibilizado na plataforma [Keggle](https://www.kaggle.com/competitions/titanic/data?select=test.csv). Mais especificamente, estamos utilizando os dados de treinamento [train.csv](train.csv).

## Como executar esse projeto

Para executar esse projeto você precisa ter instalado:

- Python versão >= 3.14.3
- Pip versão >= 25.1.1

Crie um ambiente virtual python para instalar os módulos necessários:

```bash
python3 -m venv venv
```

Ative o ambiente virtual:


```bash
source venv/bin/activate
```

Instale as bibliotecas necessárias para execução:

```bash
pip install -r requirements.txt
```

Execute o projeto

```bash
python3 titanic.py
```

## Classificação de variáveis

| Nome        | Classificação         | Exemplo                                        |
| ----------- | --------------------- | ---------------------------------------------- |
| PassangerId | Quantitativa discreta | 0, 1, 2, ...                                   |
| Survived    | Qualitativa nominal   | 0 = Não sobreviveu, 1 = Sobreviveu             |
| Pclass      | Qualitativa ordinal   | 1ª, 2ª ou 3ª classe                            |
| Name        | Qualitativa nominal   | Um nome completo                               |
| Sex         | Qualitativa nominal   | male ou female                                 |
| Age         | Quantitativa discreta | 22, 38, ...                                    |
| SibSp       | Quantitativa discreta | Número de irmãos ou esposas á bordo            |
| Parch       | Quantitativa discreta | Número de parentes ou filhos á bordo           |
| Ticket      | Quantitativa discreta | Número do ticket                               |
| Fare        | Quantitativa contínua | Preço da passagem                              |
| Cabin       | Qualitativa nominal   | Cabine                                         |
| Enbarked    | Qualitativa ordinal   | C = Cherbourg, Q = Queenstown, S = Southampton |

# Exploração e Diagnóstico Estrutural

### Dimensões

- **Total de instâncias:** 891
- **Total de atributos:** 12

### Granularidade

Cada linha individual neste conjunto representa uma pessoa que estava à bordo do Titanic.

### Integridade

Sim, existem valores faltantes.

| Nome da propriedade | Proporção de ausência |
| ------------------- | --------------------- |
| Age                 | 177                   |
| Cabin               | 687                   |
| Embarked            | 2                     |

### Sumário estatístico

- **Média:**

| Nome da propriedade | Média      |
| ------------------- | ---------- |
| PassangerId         | 446.000000 |
| Survived            | 0.383838   |
| Pclass              | 2.308642   |
| Age                 | 29.699118  |
| SibSP               | 0.523008   |
| Parch               | 0.381594   |
| Fare                | 32.204208  |

- **Desvio padrão:**
  
| Nome da propriedade | Média      |
| ------------------- | ---------- |
| PassangerId         | 257.353842 |
| Survived            | 0.486592   |
| Pclass              | 0.836071   |
| Age                 | 14.526497  |
| SibSP               | 1.102743   |
| Parch               | 0.806057   |
| Fare                | 49.693429  |

- **Valor mínimo e máximo:**

| Nome da propriedade | Min  | Max      |
| ------------------- | ---- | -------- |
| PassangerId         | 1    | 891      |
| Survived            | 0    | 1        |
| Pclass              | 1    | 3        |
| Age                 | 0.42 | 80       |
| SibSP               | 0    | 8        |
| Parch               | 0    | 6        |
| Fare                | 0.0  | 512.3292 |

- **Quartis:**

| Nome da propriedade | Q1     | Q2      | Q3      |
| ------------------- | ------ | ------- | ------- |
| PassangerId         | 223.5  | 446.0   | 668.5   |
| Survived            | 0.0    | 0.0     | 1.0     |
| Pclass              | 2.0    | 3.0     | 3.0     |
| Age                 | 20.125 | 28.000  | 38.000  |
| SibSP               | 0.0    | 0.0     | 1.0     |
| Parch               | 0.0    | 0.0     | 0.0     |
| Fare                | 7.9104 | 14.4542 | 31.0000 |