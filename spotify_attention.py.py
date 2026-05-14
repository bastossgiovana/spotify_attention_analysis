import pandas as pd
import matplotlib.pyplot as plt

url = 'dataset.csv'

df = pd.read_csv(url, sep=',')

print(df.info())
print(df.describe())
print(df.shape)

df = df.dropna()

df['duration_min'] = df['duration_ms'] / 60000

musicas_populares = df['popularity'] > 80

musicas_curtas = df['duration_min'] <= 3

selecao_final = musicas_populares & musicas_curtas

df_virais_curtos = df[selecao_final]

print('Músicas curtas viralizadas: ')

print(
    df_virais_curtos[
        ['track_name', 'artists', 'duration_min', 'popularity']
    ].head(10)
)

df_popularidade_genero = (
    df.groupby('track_genre')[['popularity']]
    .mean()
    .sort_values('popularity', ascending=False)
)

df_musicas_curtas = (df.sort_values('duration_min'))

print('Músicas mais curtas: ')

print(
    df_musicas_curtas[
        ['track_name', 'artists', 'duration_min']
    ].head(10)
)

df['attention_score'] = (
    df['popularity'] / df['duration_min']
)

df_indice_atencao = df.sort_values(
    'attention_score',
    ascending=False
)

print('Músicas com maiores índices de atenção ')

print(
    df_indice_atencao[
        ['track_name', 'artists', 'attention_score']
    ].head(10)
)

df_generos = (df['track_genre'].value_counts())

print('Gêneros mais frequentes: ')

print(df_generos.head(10))

df_virais_curtos.to_csv(
    'df_virais_curtos.csv',
    index=False,
    sep=','
)

top_generos = df_generos.head(10)

top_generos.plot(kind='bar')

plt.title('Top 10 gêneros mais frequentes')
plt.xlabel('Gênero')
plt.ylabel('Quantidade')

plt.show()

print('Arquivo CSV exportado com sucesso!')