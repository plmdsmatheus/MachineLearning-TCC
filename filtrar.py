import pandas as pd

# Settings for the filtering process
file_path = 'final_dataset.csv'
output_file = 'filtered_dataset.csv'

# List of columns to keep in the filtered dataset
desired_columns = [
    "flow duration", "tot fwd pkts", "tot bwd pkts", "totlen fwd pkts",
    "totlen bwd pkts", "fwd pkt len max", "fwd pkt len min", "fwd pkt len mean",
    "fwd pkt len std", "bwd pkt len max", "bwd pkt len min", "bwd pkt len mean",
    "bwd pkt len std", "flow byts/s", "flow pkts/s", "flow iat mean",
    "flow iat std", "flow iat max", "flow iat min", "fwd iat tot",
    "fwd iat mean", "fwd iat std", "fwd iat max", "fwd iat min",
    "bwd iat tot", "bwd iat mean", "bwd iat std", "bwd iat max", "bwd iat min",
    "pkt len min", "pkt len max", "pkt len mean", "pkt len std", "pkt len var",
    "fin flag cnt", "syn flag cnt", "rst flag cnt", "ack flag cnt",
    "down/up ratio", "pkt size avg", "fwd seg size avg", "bwd seg size avg",
    "subflow fwd pkts", "subflow fwd byts", "subflow bwd pkts", "subflow bwd byts",
    "active mean", "active std", "active max", "active min", "idle mean",
    "idle std", "idle max", "idle min", "label"
]

# Normalizing the column names
normalized_desired_columns = [col.lower().strip() for col in desired_columns]

# Buffer size for reading the file
buffer_size = 150000 

# Open the output file in write mode
with open(output_file, 'w') as output:
    # Read the file in chunks
    for chunk in pd.read_csv(file_path, chunksize=buffer_size):
        # Normalize the column names
        chunk.columns = chunk.columns.str.strip().str.lower()

        # Debug: print the columns available in the chunk
        print("Collumns avalible in the chunk: ", list(chunk.columns))

        # Ignore the 'unnamed: 0' column if it exists
        if 'unnamed: 0' in chunk.columns:
            chunk = chunk.drop(columns=['unnamed: 0'])

        # Verify which columns are present in the chunk
        existing_columns = [col for col in normalized_desired_columns if col in chunk.columns]

        # Filter the chunk to keep only the desired columns
        filtered_chunk = chunk[existing_columns]

        # Save the filtered chunk to the output file
        if output.tell() == 0:  # Verify if the file is empty
            filtered_chunk.to_csv(output, index=False)
        else:
            filtered_chunk.to_csv(output, index=False, header=False)
