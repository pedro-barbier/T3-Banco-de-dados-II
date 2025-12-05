import pandas as pd

df = pd.read_csv("video_games_sales.csv")

# Preenche publishers faltantes com 'Unknown'
df['Publisher'] = df['Publisher'].fillna("Unknown")

# Remove registros com ano faltante
df = df.dropna(subset=['Year'])

# Salvar dataset tratado
df.to_csv("video_games_sales_clean.csv", index=False)

print("Tratamento concluído!")
