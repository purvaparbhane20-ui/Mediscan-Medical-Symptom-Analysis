from diagnosis import predict_disease

symptoms = [
    "fever",
    "cough",
    "fatigue"
]

disease, results = predict_disease(symptoms)

print("AI Medical Diagnosis System")
print("---------------------------")
print("Matched condition:", disease)
print("Symptom matching scores:")

for name, score in results.items():
    print(name, ":", score, "%")

print("\nNote: Educational demonstration only.")