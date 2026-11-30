from prediction_logger import load_predictions
import json
def summarize_predictions(predictions):
    data = {}
    predictions_count = 0
    Legitimate_count=0 
    Phishing_count= 0 
    for prediction in predictions:
        predictions_count+=1 
        if prediction["prediction"] == "Legitimate":
            Legitimate_count+=1 
        elif prediction["prediction"] == "Phishing":
            Phishing_count+=1 
    data["total"] = predictions_count
    data["Legitimate"] = Legitimate_count
    data["Phishing"] =Phishing_count
    return data
def filter_confidence(predictions,threshold=0.80):
    data=[]
    for prediction in predictions:
        if prediction["confidence"]>= threshold:
            data.append(prediction["confidence"])
    return data
    
def calculate_average(data):
    if not data:
        return None
    total = 0
    for scores in data:
        total+=scores
    average=total/len(data)
    return average
def generate_report(predictions, threshold=0.80):
    data = summarize_predictions(predictions)
    filtered_scores = filter_confidence(predictions, threshold)
    average_confidence = calculate_average(filtered_scores)

    data["high_confidence_count"] = len(filtered_scores)
    data["average_confidence"] = round(average_confidence, 4) if average_confidence is not None else None

    return data
if __name__ == "__main__":
    predictions = load_predictions("predictions.json")

    if predictions is None:
        print("Unable to load predictions.")
    else:
        report = generate_report(predictions)
        print(json.dumps(report, indent=4))
