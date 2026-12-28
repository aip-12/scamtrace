# SCAMTRACE
### An Explainable Cross-Channel Digital Scam Investigation and Evidence Correlation System

**SCAMTRACE** is a Python-based cybersecurity prototype designed to analyse suspicious digital messages, extract technical indicators, assess potential threats, and identify possible connections between evidence collected across different communication channels.

Rather than examining each message independently, SCAMTRACE focuses on correlating shared technical indicators to provide a more connected and explainable investigation.

---

## 1. Problem Statement

Digital scams frequently use multiple communication channels, including SMS, email, phone numbers, and suspicious websites.

When evidence is examined separately, identifying relationships between seemingly different suspicious messages can be difficult.

SCAMTRACE addresses this challenge by combining evidence extraction, heuristic risk assessment, and cross-channel evidence correlation into a single investigation workflow.

## 2. Project Objectives

- Analyse messages from different communication channels.
- Extract URLs, domains, phone numbers, suspicious keywords, and credential requests.
- Identify potential suspicious indicators.
- Assign explainable heuristic risk scores.
- Correlate messages using shared technical indicators.
- Maintain evidence source information to trace indicators back to their original messages.
- Generate structured investigation reports in JSON format.

## 3. Key Features

### Evidence Extraction
Extracts:
- URLs
- Domains
- Phone numbers
- Suspicious keywords
- Sensitive credential requests

### Threat Risk Assessment
- Calculates a heuristic risk score.
- Classifies messages as Low, Medium, or High risk.
- Provides explanations for the assigned risk score.

### Cross-Channel Evidence Correlation
- Compares evidence extracted from different messages.
- Identifies shared domains, phone numbers, and exact URLs.
- Detects possible relationships even when complete URLs differ.
- Generates a correlation score and supporting explanations.

### Evidence Provenance
Maintains records showing:
- The extracted technical indicator.
- Its indicator type.
- The original message number.
- The communication channel.

### Investigation Dashboard
A Streamlit-based interface provides:
- Message input and analysis.
- Individual threat assessment.
- Extracted evidence display.
- Cross-channel correlation results.
- Evidence source records.
- JSON investigation report download.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core investigation engine |
| Streamlit | Interactive dashboard |
| Regular Expressions | Evidence extraction |
| Git | Version control |
| GitHub | Source code management |
| JSON | Structured investigation reports |
| CSS | Dashboard styling |

## 5. System Modules

1. `extractor.py` — Extracts technical and suspicious indicators.
2. `risk_analyzer.py` — Calculates risk scores and classifies threats.
3. `correlator.py` — Identifies relationships between messages.
4. `investigator.py` — Combines the investigation modules and maintains evidence source records.
5. `app.py` — Provides the Streamlit investigation interface.

## 6. Project Workflow

1. Enter messages and their communication channels.
2. Extract relevant technical indicators.
3. Analyse suspicious patterns.
4. Calculate individual message risk scores.
5. Compare evidence across messages.
6. Identify possible cross-channel relationships.
7. Generate an explainable investigation report.
8. Download the report in JSON format.

## 7. Installation and Execution

### Prerequisites
- Python 3.10 or later
- Visual Studio Code (recommended)
- Git

### Clone the Repository

```bash
git clone https://github.com/aip-12/scamtrace.git
cd scamtrace
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

### Activate the Environment (Windows PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
python -m pip install streamlit
```

### Run the Application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal to access the SCAMTRACE dashboard.

## 8. Testing and Validation

The prototype was manually tested using synthetic messages across five scenarios.

| Test Scenario | Expected Behaviour | Result |
|---|---|---|
| Harmless message | No suspicious indicators; Low risk | Passed |
| Suspicious message without URL | Detect suspicious keywords and credential requests | Passed |
| Unrelated messages | No false cross-channel connection | Passed |
| Same domain with different URLs | Identify shared-domain relationship | Passed |
| Empty input | Display validation warning | Passed |

All five manual test scenarios produced the expected results.

### Automated Testing

SCAMTRACE includes automated unit tests using Python's built-in `unittest` framework.

The test suite currently contains six tests covering:

- URL and domain extraction.
- Indian mobile phone number extraction.
- Risk-level classification.
- Sensitive credential request detection.
- Correlation of messages sharing the same domain across different channels.
- Separation of unrelated messages.

**Run automated tests:**

```bash
python -m unittest discover -s tests -v
```

**Latest test result:** 6 tests passed successfully.

## 9. Limitations and Future Scope

SCAMTRACE is an educational prototype and has certain limitations:

- Risk assessment uses predefined heuristic rules rather than a trained machine learning model.
- Risk scores are indicators, not probabilities of fraud.
- Phone number extraction currently focuses on Indian mobile number formats.
- URL extraction does not independently verify website reputation or malicious activity.
- Correlation is based on shared technical indicators and does not establish definitive attribution.
- The current prototype primarily analyses text-based messages.

### Potential Future Enhancements

- Screenshot and image-based evidence extraction using OCR.
- External URL reputation and threat intelligence integration.
- Advanced phishing and scam pattern detection.
- Expanded phone number and communication channel support.
- Automated investigation report improvements.
- More comprehensive automated testing.

## 10. Project Status

**Working Educational Prototype — Core Implementation and Initial Manual Testing Completed.**

SCAMTRACE was developed as a focused five-day cybersecurity project, combining practical Python development, evidence analysis, explainable risk assessment, and cross-channel correlation.

## 11. Disclaimer

SCAMTRACE is an educational cybersecurity prototype intended to support preliminary analysis of suspicious digital messages.

Its findings should not be treated as definitive proof of fraudulent activity. Risk scores and correlation results are heuristic indicators and require further investigation and verification.

All demonstration scenarios use synthetic data. SCAMTRACE does not access bank systems or verify real-world financial transactions.

---

**SCAMTRACE**

*Digital Scam Investigation • Evidence Intelligence*

*Smart investigation. Safer tomorrow.*