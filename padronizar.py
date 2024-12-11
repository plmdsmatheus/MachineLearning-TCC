import pandas as pd
from sklearn.preprocessing import MinMaxScaler
import numpy as np

# Settings for the standardization process
file_path = 'filtered_dataset.csv'
output_file = 'standardized_dataset.csv'

# Load the dataset 
df = pd.read_csv(file_path)

# replace infinite values with NaN (if any)
df.replace([np.inf, -np.inf], np.nan, inplace=True)

# Remove NaN values (if any)
df.dropna(inplace=True)

# Remove duplicate rows (if any)
df.drop_duplicates(inplace=True)

# Initialize the Min-Max scaler
scaler = MinMaxScaler()

# Select the numeric columns, ignore the 'label' column
colunas_numericas = df.select_dtypes(include=['float64', 'int64']).columns

# Aplicate the Min-Max scaler to the numeric columns
df[colunas_numericas] = scaler.fit_transform(df[colunas_numericas])

# Convert the numeric columns to float32 or int32 to save memory
for col in colunas_numericas:
    if df[col].dtype == 'float64':
        df[col] = df[col].astype('float32')
    elif df[col].dtype == 'int64':
        df[col] = df[col].astype('int32')

# Save the standardized dataset to a new file
df.to_csv(output_file, index=False)

print("Dataset is finish!")