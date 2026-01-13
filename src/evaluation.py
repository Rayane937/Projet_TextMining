from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


def evaluate(y_true, y_pred, labels=None):
    results = {
        "accuracy": accuracy_score(y_true, y_pred),
        "confusion_matrix": confusion_matrix(y_true, y_pred, labels=labels),
        "report": classification_report(y_true, y_pred)
    }
    return results


def fifa_baseline_predict(score1, score2, threshold=50):
    # Predict draw if teams are close
    if abs(score1 - score2) <= threshold:
        return 0  # Draw
    # Predict team1 win
    elif score1 > score2:
        return 1
    # Predict team2 win
    else:
        return 2
