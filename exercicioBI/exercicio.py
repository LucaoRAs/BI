import pandas as pd

# ========================
url_country = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/WorldDBTables/CountryTable.csv"
df = pd.read_csv(url_country)

# Corrigir coluna de expectativa de vida
df['life_expectancy'] = (
    df['life_expectancy']
    .replace("NULL", None)         
    .astype(str)                    
    .str.replace(".", "", regex=False) 
    .str.replace(",", ".", regex=False) 
)

df['life_expectancy'] = pd.to_numeric(df['life_expectancy'], errors="coerce")

# População de cada continente
populacao_continente = df.groupby('continent')['population'].sum()
print("=== População de cada continente ===")
print(populacao_continente)
print("\n")

# Média da expectativa de vida
media_expectativa_vida = df['life_expectancy'].mean()
print(f"=== Média da expectativa de vida ===\n{media_expectativa_vida:.2f}\n")

# 10 países mais populosos
top_10_populosos = df.nlargest(10, 'population')[['name', 'population']]
print("=== 10 países mais populosos ===")
print(top_10_populosos)
print("\n")

# 10 países com maior expectativa de vida
top_10_expectativa_vida = df.nlargest(10, 'life_expectancy')[['name', 'life_expectancy']]
print("=== 10 países com maior expectativa de vida ===")
print(top_10_expectativa_vida)
print("\n")

# ======================== 
url_city = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/WorldDBTables/CityTable.csv"
df_cidades = pd.read_csv(url_city)

# Média de habitantes por país 
media_habitantes_pais = df_cidades.groupby('country_code')['population'].mean()
print("=== Média de habitantes por país (CountryCode) ===")
print(media_habitantes_pais)
print("\n")

# 10 cidades mais populosas
top_10_cidades_populosas = df_cidades.nlargest(10, 'population')[['name', 'population']]
print("=== 10 cidades mais populosas ===")
print(top_10_cidades_populosas)
print("\n")
