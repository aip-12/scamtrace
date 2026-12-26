
from src.extractor import analyze_message
from src.risk_analyzer import analyze_risk, classify_risk
from src.correlator import find_related_messages


def investigate_messages(messages):

    investigation_results = []

    for item in messages:

        message = item["text"]
        channel = item["channel"]

        evidence = analyze_message(message)

        risk_score, risk_reasons = analyze_risk(evidence)

        risk_level = classify_risk(risk_score)

        investigation_results.append({
            "channel": channel,
            "message": message,
            "evidence": evidence,
            "risk_score": risk_score,
            "risk_level": risk_level,
            "risk_reasons": risk_reasons
        })

    all_evidence = []

    for result in investigation_results:
        evidence_record = result["evidence"].copy()
        evidence_record["channel"] = result["channel"]
        all_evidence.append(evidence_record)

    evidence_sources = []

    for index, result in enumerate(investigation_results):

        for domain in result["evidence"]["domains"]:
            evidence_sources.append({
                "indicator": domain,
                "type": "domain",
                "message_number": index + 1,
                "channel": result["channel"]
            })

        for phone in result["evidence"]["phone_numbers"]:
            evidence_sources.append({
                "indicator": phone,
                "type": "phone_number",
                "message_number": index + 1,
                "channel": result["channel"]
            })

        for url in result["evidence"]["urls"]:
            evidence_sources.append({
                "indicator": url,
                "type": "url",
                "message_number": index + 1,
                "channel": result["channel"]
            })

    related_messages = find_related_messages(all_evidence)

    return {
        "message_results": investigation_results,
        "related_messages": related_messages,
        "evidence_sources": evidence_sources
    }
