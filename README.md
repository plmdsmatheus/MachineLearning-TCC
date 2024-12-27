# MachineLearning-TCC
Contagem de classes no dataset:
Benign (0): 4128635
DDoS (1): 3915940

Proporção:
Benign (0): 51.32%
DDoS (1): 48.68%

Divisão do dataset:

Tamanho do conjunto Treinamento: 5631202 amostras
Proporções no conjunto Treinamento:
Benign (0): 51.32%
DDoS (1): 48.68%

Tamanho do conjunto Teste: 1608915 amostras
Proporções no conjunto Teste:
Benign (0): 51.32%
DDoS (1): 48.68%

Tamanho do conjunto Validação: 804458 amostras
Proporções no conjunto Validação:
Benign (0): 51.32%
DDoS (1): 48.68%

Distribuição total (aproximada):
Treinamento: 5631202 amostras
Teste: 1608915 amostras
Validação: 804458 amostras


Passo a passo -
1. normalização dos dados (minmaxscaler)
2. codificação das labels (ddos: 1, benign: 0)
3. contagem da codificação (opcional, só validação)
4. divisão do dataset em 3 (treinamento, teste e validação)
5. checagem da divisão
6. treinamento 

