# Detecção de Ataques DDoS com Machine Learning

Código do meu **Trabalho de Conclusão de Curso** em Análise e Desenvolvimento de Sistemas (IFRN). O objetivo é classificar fluxos de rede como **tráfego normal (Benign)** ou **ataque DDoS**, usando um modelo de Machine Learning treinado sobre um dataset com mais de **8 milhões de fluxos**.

O projeto cobre toda a preparação dos dados: seleção de features, limpeza, normalização, codificação das classes, divisão estratificada e treinamento de um classificador **SVM**.

## O dataset

Um dataset público de fluxos de rede, em que cada linha descreve uma conexão com estatísticas extraídas no formato do CICFlowMeter (duração do fluxo, contagem e tamanho de pacotes, tempos entre pacotes, flags TCP etc.) e um rótulo `Benign` ou `ddos`.

Depois da limpeza, o dataset ficou com **8.044.575 fluxos** e as classes quase balanceadas:

| Classe | Rótulo | Fluxos | Proporção |
|---|---|---|---|
| Benign | 0 | 4.128.635 | 51,32% |
| DDoS | 1 | 3.915.940 | 48,68% |

Das colunas originais, foram mantidas **54 features** de comportamento do fluxo, mais o rótulo. Colunas que só identificam o fluxo (como endereços e horário) ficam de fora, porque fariam o modelo decorar a rede em vez de aprender o padrão do ataque.

> Os arquivos CSV não estão no repositório por causa do tamanho (vários GB). Para rodar, coloque o dataset na raiz com o nome `final_dataset.csv`.

## Pipeline

```
final_dataset.csv
   │  filtrar.py            seleciona as 54 features + label (leitura em blocos de 150 mil linhas)
   ▼
filtered_dataset.csv
   │  padronizar.py         remove infinitos, nulos e duplicatas · MinMaxScaler · float32 para economizar memória
   ▼
dataset padronizado
   │  etapa_dois/codification.py   Benign → 0, ddos → 1
   ▼
dataset_codificado.csv
   │  etapa_dois/counting.py       confere a contagem e a proporção das classes
   │  etapa_dois/divide.py         divisão estratificada 70% treino / 20% teste / 10% validação
   ▼
train / test / validation_dataset.csv
   │  etapa_dois/checkdivision.py  confere tamanho e proporção de cada conjunto
   │  etapa_dois/training.py       treina o SVM (kernel linear) e gera o classification_report
   ▼
precision · recall · f1-score
```

### Divisão dos dados

A divisão é **estratificada**, então os três conjuntos mantêm a mesma proporção de classes do dataset completo:

| Conjunto | Fluxos | Benign | DDoS |
|---|---|---|---|
| Treinamento (70%) | 5.631.202 | 51,32% | 48,68% |
| Teste (20%) | 1.608.915 | 51,32% | 48,68% |
| Validação (10%) | 804.458 | 51,32% | 48,68% |

## Trabalhando com dados grandes

Com mais de 8 milhões de linhas, o dataset não cabe confortavelmente na memória de uma máquina comum. Por isso quase todas as etapas leem e escrevem o CSV **em blocos** (`chunksize` do pandas) e convertem as colunas numéricas para `float32`/`int32`, o que reduz o uso de memória pela metade.

## Stack

Python · pandas · NumPy · scikit-learn (MinMaxScaler, train_test_split, SVC, classification_report)

## Como rodar

```bash
git clone https://github.com/plmdsmatheus/MachineLearning-TCC.git
cd MachineLearning-TCC

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install pandas numpy scikit-learn

# coloque o dataset na raiz como final_dataset.csv e rode em ordem:
python filtrar.py
python padronizar.py
cd etapa_dois
python codification.py
python counting.py        # opcional, só para conferência
python divide.py
python checkdivision.py   # opcional, só para conferência
python training.py
```

> **Atenção aos nomes de arquivo:** `padronizar.py` salva `standardized_dataset.csv`, mas `codification.py` lê `dataset_padronizado.csv`. Renomeie o arquivo entre essas etapas (ou ajuste o caminho no script). Os scripts da `etapa_dois/` esperam os CSVs na mesma pasta em que são executados.

## Limitações e próximos passos

Este repositório registra a versão do código usada no TCC. Revendo hoje, há pontos que eu melhoraria:

- **Treinamento em blocos com SVM.** O `SVC` do scikit-learn não aprende de forma incremental: cada `fit()` recomeça do zero, então o modelo final só reflete o último bloco de 100 mil linhas. O caminho certo para esse volume de dados é usar `SGDClassifier(loss="hinge")` com `partial_fit`, ou `LinearSVC` numa amostra estratificada.
- **Normalização antes da divisão.** O `MinMaxScaler` é ajustado no dataset inteiro antes de separar treino e teste, o que deixa vazar informação do teste para o treino. O ideal é ajustar o scaler só no conjunto de treino.
- **Avaliação parcial.** O `training.py` avalia o modelo só no primeiro bloco do conjunto de teste, e o conjunto de validação ainda não é usado.
- **Próximos passos:**
  - [ ] Comparar com modelos de árvore (Random Forest, XGBoost), que costumam ir muito bem nesse tipo de dado
  - [ ] Matriz de confusão e curva ROC
  - [ ] Busca de hiperparâmetros usando o conjunto de validação
  - [ ] Unificar os scripts num pipeline único com caminhos configuráveis
