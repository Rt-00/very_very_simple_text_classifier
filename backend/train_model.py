"""
Script de treinamento de um modelo simples de classificação de texto.

Este arquivo não faz parte da API.
Ele existe para:
- treinar o modelo
- gerar um artefato (.joblib)
- permitir versionamento e re-treino controlado

Separar treino de inferência é regra em ML aplicado.
"""

# Import o TF-IDF, responsável pr transformar texto em números
# TF-IDF = Term Frequency - Inverse Document Frequency
# Resumindo: mede quão importante uma palavra é em um texto
from sklearn.feature_extraction.text import TfidfVectorizer

# Modelo de classificação linear
# Logistic Regression funciona muito bem para texto + TF-IDF
# É rápido, interpretável e um ótimo baseline
from sklearn.linear_model import LogisticRegression

# Pipeline conecta várias etapas em uma única "caixa"
# Evita erros e garante que o mesmo pré-processamento
# usado no treino seja usado na inferência
from sklearn.pipeline import Pipeline

# Joblib é usado para salvar (serializando) objetos grandes de ML
import joblib

# Dataset mínimo (apenas para aprendizado)
# Em projetos reais viraria:
# - banco de dados
# - arquivos CSV
# - rotulagem manual
texts = [
    "I love this product",
    "This is awesome",
    "Excellent experience",
    "I hate this",
    "This is terrible",
    "Awful quality",
    "It is okay",
    "Nothing special",
]

# Correspondentes aos textos acima
# O modelo aprende a associar padrões de palavras a essas classes
labels = [
    "positive",
    "positive",
    "positive",
    "negative",
    "negative",
    "negative",
    "neutral",
    "neutral",
]


# Pipeline garante que:
# texto cru -> vetor numérico -> modelo
# sempre nessa mesma ordem e da mesma forma
pipeline = Pipeline(
    [
        (
            # Etapa 1: transforma texto em vetor numérico
            # O TfidfVectorizer:
            # - tokeniza o texto
            # - calcula frequências
            # - normaliza pesos
            "tfidf",
            TfidfVectorizer(),
        ),
        (
            # Etapa 2: classificador
            # LogisticRegression retorna probabilidades,
            # o que é ótimo para gerar um "score de confiança"
            "clf",
            LogisticRegression(max_iter=8000),
        ),
    ]
)

# Aqui acontece o aprendizado de verdade:
# - O TF-IDF aprende o vocabulário
# - o classificador aprende os pesos
#
# Isso pode ser "caro" em datasets grandes,
# por isso NÃO é feito dentro da API
pipeline.fit(texts, labels)

# Persistência do modelo treinado
# Salvamos o pipeline inteiro:
# - vetorizador
# - modelo
#
# Isso garante que, na inferência, o texto
# seja transformado da mesma forma que no treino.
joblib.dump(pipeline, "app/model.joblib")

print("Modelo treinado e salvo em app/model.joblib")
