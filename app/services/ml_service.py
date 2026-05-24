import joblib
import numpy as np

def predict_disease(symptoms: list, model, encoder, symptoms_list):
    input_vector = np.zeros(len(symptoms_list))
    
    for symptom in symptoms:
        if symptom in symptoms_list:
            index = symptoms_list.index(symptom)
            input_vector[index] = 1
    
    prediction = model.predict([input_vector])[0]
    probabilities = model.predict_proba([input_vector])[0]
    confidence = round(float(np.max(probabilities)), 2)
    disease = encoder.inverse_transform([prediction])[0]
    
    return disease, confidence