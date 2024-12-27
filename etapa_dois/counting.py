import pandas as pd

# Caminho do arquivo codificado
file_path = 'dataset_codificado.csv'

# Carregar o arquivo em chunks e contar os rótulos
label_counts = {0: 0, 1: 0}  # Dicionário para armazenar contagens

# Processar o arquivo em partes
chunk_size = 60000
for chunk in pd.read_csv(file_path, chunksize=chunk_size):
    label_counts[0] += (chunk['label'] == 0).sum()  # Contar rótulos '0'
    label_counts[1] += (chunk['label'] == 1).sum()  # Contar rótulos '1'

# Exibir os resultados
print("Contagem de classes no dataset:")
print(f"Benign (0): {label_counts[0]}")
print(f"DDoS (1): {label_counts[1]}")

# Verificar proporção
total = label_counts[0] + label_counts[1]
print("\nProporção:")
print(f"Benign (0): {label_counts[0] / total:.2%}")
print(f"DDoS (1): {label_counts[1] / total:.2%}")
