from sklearn.model_selection import train_test_split
import pandas as pd

# Caminho do arquivo codificado
file_path = 'dataset_codificado.csv'

# Caminho dos arquivos de saída
train_path = 'train_dataset.csv'
test_path = 'test_dataset.csv'
validation_path = 'validation_dataset.csv'

# Tamanho do chunk para processamento
chunk_size = 60000

# Criar arquivos de saída com cabeçalhos (escrita inicial vazia)
header_written = {'train': False, 'test': False, 'validation': False}

# Ler o dataset em chunks
for chunk in pd.read_csv(file_path, chunksize=chunk_size):
    # Separar as features (X) e os rótulos (y)
    X = chunk.drop(columns=['label'])
    y = chunk['label']
    
    # Primeira divisão: separar 10% para validação
    X_temp, X_validation, y_temp, y_validation = train_test_split(
        X, y, test_size=0.1, random_state=42, stratify=y
    )
    
    # Segunda divisão: dividir os 90% restantes em 70% treino e 20% teste
    X_train, X_test, y_train, y_test = train_test_split(
        X_temp, y_temp, test_size=2/9, random_state=42, stratify=y_temp
    )
    
    # Salvar os dados divididos em seus respectivos arquivos
    pd.concat([X_train, y_train], axis=1).to_csv(train_path, mode='a', index=False, header=not header_written['train'])
    pd.concat([X_test, y_test], axis=1).to_csv(test_path, mode='a', index=False, header=not header_written['test'])
    pd.concat([X_validation, y_validation], axis=1).to_csv(validation_path, mode='a', index=False, header=not header_written['validation'])
    
    # Atualizar o estado dos cabeçalhos
    header_written['train'] = True
    header_written['test'] = True
    header_written['validation'] = True

print("Divisão do dataset concluída:")
print(f"Treinamento salvo em: {train_path}")
print(f"Teste salvo em: {test_path}")
print(f"Validação salva em: {validation_path}")
