import pandas as pd

df = pd.read_csv('./train.csv')

print("\nExemplos de dados contidos no Dataset do Titanic:\n")
print(df.head(5))

print("\nDimensões do Dataset:\n")
print(df.shape)

print("\nExistem valores faltantes?\n")
print(df.isnull().values.any())

print("\nSoma dos valores faltantes\n")
print(df.isnull().sum())

print("\nMédia das variáveis númericas\n")
print(df.mean(numeric_only=True))

print("\nDesvio padrão das variáveis númericas\n")
print(df.std(numeric_only=True))

print("\nValor mínimo e máximo das variáveis númericas\n")
print(df.select_dtypes(include='number').agg(['min','max']))

print("\nQuartis das variáveis númericas\n")
print(df.quantile(q=[0.25, 0.5, 0.75],numeric_only = True, ))
