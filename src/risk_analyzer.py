def analyze_risk(evidence):
    risk_score = 0
    reasons = []

    # Rule 1: Suspicious keywords
        # Rule 2: Credential requests
    credential_requests = evidence.get("credential_requests", [])

    if credential_requests:
        points = min(len(credential_requests) * 15, 30)
        risk_score += points
        reasons.append(
            f"Message requests sensitive information: {', '.join(credential_requests)}."
        )
    suspicious_keywords = evidence.get("suspicious_keywords", [])

    if suspicious_keywords:
        points = min(len(suspicious_keywords) * 5, 25)
        risk_score += points
        reasons.append(
            f"Found {len(suspicious_keywords)} suspicious keywords."
        )

    # Rule 2: URLs
    urls = evidence.get("urls", [])

    if urls:
        risk_score += 15
        reasons.append("Message contains one or more URLs.")

    # Rule 3: Phone numbers
    phone_numbers = evidence.get("phone_numbers", [])

    if phone_numbers:
        risk_score += 10
        reasons.append("Message contains a phone number.")
    risk_score = min(risk_score, 100)
    return risk_score, reasons
def classify_risk(risk_score):
    if risk_score >= 60:
        return "High"

    elif risk_score >= 30:
        return "Medium"

    else:
        return "Low"