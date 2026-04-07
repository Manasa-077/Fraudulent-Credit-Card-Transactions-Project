import pandas as pd

# Read the CSV file
df = pd.read_csv('datasets/credit_card_fraud_encoded.csv')

print('Dataset Info:')
print(f'Total rows: {len(df)}')
print(f'Columns: {df.columns.tolist()}')

print('\nis_fraud column analysis:')
print(f'Data type: {df["is_fraud"].dtype}')
print(f'Unique values: {sorted(df["is_fraud"].unique())}')
print(f'Value counts:\n{df["is_fraud"].value_counts()}')

print('\nFirst 5 rows:')
print(df.head())

# Check if there are any non-zero values
nonzero = df[df['is_fraud'] > 0]
print(f'\nRows where is_fraud > 0: {len(nonzero)}')
if len(nonzero) > 0:
    print('\nFirst few non-fraudulent rows:')
    print(nonzero.head())
