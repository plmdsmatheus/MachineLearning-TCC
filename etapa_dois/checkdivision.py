import pandas as pd

# Caminho dos arquivos divididos
train_path = 'train_dataset.csv'
test_path = 'test_dataset.csv'
validation_path = 'validation_dataset.csv'

# Função para verificar o tamanho e a distribuição de classes em chunks
def verificar_tamanho_e_proporcao_em_chunks(file_path, nome_conjunto, chunk_size=100000):
    tamanho = 0
    classe_counts = {0: 0, 1: 0}  # Contagem para 'Benign' (0) e 'DDoS' (1)
    
    for chunk in pd.read_csv(file_path, chunksize=chunk_size):
        tamanho += chunk.shape[0]
        for label in chunk['label']:
            classe_counts[label] += 1

    proporcao = {key: (count / tamanho) * 100 for key, count in classe_counts.items()}
    
    print(f"\nTamanho do conjunto {nome_conjunto}: {tamanho} amostras")
    print(f"Proporções no conjunto {nome_conjunto}:")
    print(f"Benign (0): {proporcao[0]:.2f}%")
    print(f"DDoS (1): {proporcao[1]:.2f}%")
    
    return tamanho, proporcao

# Verificar para treino, teste e validação
tamanho_train, proporcao_train = verificar_tamanho_e_proporcao_em_chunks(train_path, "Treinamento")
tamanho_test, proporcao_test = verificar_tamanho_e_proporcao_em_chunks(test_path, "Teste")
tamanho_validation, proporcao_validation = verificar_tamanho_e_proporcao_em_chunks(validation_path, "Validação")

# Confirmar a distribuição geral
tamanho_total = tamanho_train + tamanho_test + tamanho_validation
print(f"\nDistribuição total (aproximada):")
print(f"Treinamento: {tamanho_train} amostras")
print(f"Teste: {tamanho_test} amostras")
print(f"Validação: {tamanho_validation} amostras")
