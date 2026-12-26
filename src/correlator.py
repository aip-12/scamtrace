def compare_evidence(evidence_a, evidence_b):

    common_domains = set(evidence_a.get("domains", [])) & set(evidence_b.get("domains", []))

    common_phones = set(evidence_a.get("phone_numbers", [])) & set(evidence_b.get("phone_numbers", []))

    common_urls = set(evidence_a.get("urls", [])) & set(evidence_b.get("urls", []))

    common_keywords = set(evidence_a.get("suspicious_keywords", [])) & set(evidence_b.get("suspicious_keywords", []))

    common_credentials = set(evidence_a.get("credential_requests", [])) & set(evidence_b.get("credential_requests", []))

    return {
        "common_domains": list(common_domains),
        "common_phones": list(common_phones),
        "common_urls": list(common_urls),
        "common_keywords": list(common_keywords),
        "common_credentials": list(common_credentials)
    }
def find_related_messages(messages):
    related_pairs = []

    for i in range(len(messages)):
        for j in range(i + 1, len(messages)):

            comparison = compare_evidence(messages[i], messages[j])

            has_common_evidence = (
                comparison["common_domains"]
                or comparison["common_phones"]
                or comparison["common_urls"]
            )

            if has_common_evidence:
                reasons = []
                correlation_score = 0

                if comparison["common_domains"]:
                    correlation_score += 30
                    reasons.append(
                        "Both messages contain the same domain."
                    )

                if comparison["common_phones"]:
                    correlation_score += 30
                    reasons.append(
                        "Both messages contain the same phone number."
                    )

                if comparison["common_urls"]:
                    correlation_score += 40
                    reasons.append(
                        "Both messages contain the same URL."
                    )

                related_pairs.append({
    "message_1": i + 1,
    "message_2": j + 1,
    "channel_1": messages[i].get("channel", "Unknown"),
    "channel_2": messages[j].get("channel", "Unknown"),
    "cross_channel": (
        messages[i].get("channel") != messages[j].get("channel")
    ),
    "shared_evidence": comparison,
    "correlation_score": correlation_score,
    "explanation": reasons
})

    return related_pairs