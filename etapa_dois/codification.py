import pandas as pd

# Caminho do arquivo CSV original
file_path = 'dataset_padronizado.csv'

# Caminho para o novo arquivo CSV codificado
output_path = 'dataset_codificado.csv'

# Tamanho do chunk
chunk_size = 60000

# Criar um arquivo de saída vazio com o cabeçalho
header_written = False

# Ler e processar o arquivo em partes
for chunk in pd.read_csv(file_path, chunksize=chunk_size):
    # Codificar a coluna 'label'
    chunk['label'] = chunk['label'].map({'Benign': 0, 'ddos': 1})
    
    # Gravar o chunk processado no novo arquivo
    chunk.to_csv(output_path, mode='a', index=False, header=not header_written)
    header_written = True  # Após a primeira escrita, desativar o cabeçalho

print("Dataset codificado e salvo em:", output_path)
