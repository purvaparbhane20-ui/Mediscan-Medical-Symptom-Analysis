import json
import os

FILE_PATH = os.path.join(
    os.path.dirname(__file__),
    "symptoms.json"
)


def predict_disease(user_symptoms):

    with open(FILE_PATH, "r") as file:
        disease_data = json.load(file)

    results = {}

    for disease, symptoms in disease_data.items():

        matches = set(user_symptoms).intersection(symptoms)

        score = len(matches) / len(symptoms) * 100

        results[disease] = round(score, 2)

    predicted = max(results, key=results.get)

    return predicted, results