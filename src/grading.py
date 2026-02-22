# src/grading.py

def score_to_grade(score):
    """
    Classify a numeric score into a simple grade.
    Rules:
      - score < 0 or score > 100 -> raise ValueError
      - 90..100 -> "A"
      - 70..89  -> "B"
      - 50..69  -> "C"
      - < 50    -> "D"
    """
    if not isinstance(score, (int, float)):
        raise TypeError("score must be a number")

    if score < 0 or score > 100:
        raise ValueError("score must be between 0 and 100")

    if score >= 90:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 50:
        return "C"
    else:
        return "D"