import joblib
from pathlib import Path

MODEL_PATH = Path(__file__).parent / "model.joblib"

# O modelo é carregado uma única vez, na inicialização do módulo
model = joblib.load(MODEL_PATH)


def analyze_text(text: str):
    # Prediz a classe mais provável
    prediction = model.predict([text])[0]

    # Retorna um array de probabilidades para cada classe
    probabilities = model.predict_proba([text])[0]

    # confidence = maior probabilidade associada à predição
    confidence = max(probabilities)

    return {"label": prediction, "score": float(confidence)}
