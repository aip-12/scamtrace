
import unittest

from src.extractor import analyze_message
from src.risk_analyzer import analyze_risk, classify_risk
from src.correlator import compare_evidence, find_related_messages


class TestScamtrace(unittest.TestCase):

    def test_extract_url_and_domain(self):
        message = "Visit https://fake-bank.example/login"

        evidence = analyze_message(message)

        self.assertEqual(
            evidence["urls"],
            ["https://fake-bank.example/login"]
        )
        self.assertEqual(
            evidence["domains"],
            ["fake-bank.example"]
        )

    def test_extract_phone_number(self):
        message = "Call +91 9876543210 immediately."

        evidence = analyze_message(message)

        self.assertIn("+91 9876543210", evidence["phone_numbers"])

    def test_risk_classification(self):
        self.assertEqual(classify_risk(10), "Low")
        self.assertEqual(classify_risk(35), "Medium")
        self.assertEqual(classify_risk(70), "High")

    def test_credential_request_increases_risk(self):
        evidence = analyze_message(
            "Please share your OTP immediately."
        )

        score, reasons = analyze_risk(evidence)

        self.assertGreater(score, 0)
        self.assertTrue(reasons)
        self.assertIn("otp", evidence["credential_requests"])

    
    def test_same_domain_messages_are_related(self):
        raw_messages = [
            {
                "channel": "SMS",
                "text": "Visit https://demo.example/login"
            },
            {
                "channel": "Email",
                "text": "Visit https://demo.example/verify"
            }
        ]

        messages = []

        for item in raw_messages:
            evidence = analyze_message(item["text"])
            evidence["channel"] = item["channel"]
            messages.append(evidence)

        related = find_related_messages(messages)

        self.assertEqual(len(related), 1)
        self.assertTrue(related[0]["cross_channel"])
        self.assertIn(
            "demo.example",
            related[0]["shared_evidence"]["common_domains"]
        )

    def test_unrelated_messages_are_not_linked(self):
        messages = [
            {
                "channel": "SMS",
                "text": "Visit https://college.example/library"
            },
            {
                "channel": "Email",
                "text": "Visit https://sports.example/schedule"
            }
        ]

        related = find_related_messages(messages)

        self.assertEqual(len(related), 0)


if __name__ == "__main__":
    unittest.main()
