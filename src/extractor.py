import re
from urllib.parse import urlparse

def extract_urls(text):
    pattern = r'https?://\S+'
    urls = re.findall(pattern, text)
    return urls
def extract_phone_numbers(text):
    pattern = r'(?<!\w)(?:\+91[- ]?)?[6-9]\d{9}(?!\d)'
    phone_numbers = re.findall(pattern, text)
    return phone_numbers
def extract_domains(text):
    urls = extract_urls(text)
    domains = []

    for url in urls:
        domain = urlparse(url).hostname

        if domain and domain not in domains:
            domains.append(domain)

    return domains
def extract_suspicious_keywords(text):
    suspicious_keywords = [
        "urgent",
        "verify",
        "reward",
        "claim",
        "blocked",
        "account suspended",
        "click here",
        "prize",
        "free",
        "otp"
    ]

    found_keywords = []

    for keyword in suspicious_keywords:
        if keyword in text.lower():
            found_keywords.append(keyword)

    return found_keywords
def analyze_message(text):
    results = {
        "urls": extract_urls(text),
        "phone_numbers": extract_phone_numbers(text),
        "domains": extract_domains(text),
        "suspicious_keywords": extract_suspicious_keywords(text)
    }

    return results