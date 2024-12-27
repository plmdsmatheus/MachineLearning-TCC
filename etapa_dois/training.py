import pandas as pd
from sklearn import svm
from sklearn.metrics import classification_report

# Caminho para os arquivos de dados
train_path = 'train_dataset.csv'
test_path = 'test_dataset.csv'

# Função para embaralhar e carregar dados em chunks
def carregar_dados_em_chunks_embaralhados(file_path, chunk_size=100000):
    # Carregar o arquivo completo e embaralhar os dados
    data = pd.read_csv(file_path)
    data = data.sample(frac=1, random_state=42).reset_index(drop=True)  # Embaralhar os dados
    for start in range(0, len(data), chunk_size):
        end = start + chunk_size
        chunk = data[start:end]
        X = chunk.drop(columns=['label'])
        y = chunk['label']
        yield X, y

# Inicializar o modelo SVM (usando o kernel linear)
model = svm.SVC(kernel='linear', random_state=42)

# Treinamento do modelo em chunks
for X_train_chunk, y_train_chunk in carregar_dados_em_chunks_embaralhados(train_path):
    model.fit(X_train_chunk, y_train_chunk)

# Carregar e preparar os dados de teste (sem normalização)
X_test, y_test = next(carregar_dados_em_chunks_embaralhados(test_path))
# Não normalizamos os dados de teste, pois já estão escalonados entre 0 e 1

# Realizar previsões
y_pred = model.predict(X_test)

# Exibir o relatório de classificação
print("\nRelatório de Classificação (SVM):")
print(classification_report(y_test, y_pred))
