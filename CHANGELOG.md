# SCAMTRACE — Changelog

All significant project changes and improvements are recorded here.

## [0.1.0] — 25 December 2026

### Added
- Initial public GitHub repository.
- Basic project folder structure.
- Project README.
- Project proposal.
- System architecture documentation.
- Development time log.
- Initial Python message evidence extraction module.

### Status
Project foundation and initial development setup completed.

## [Unreleased]

### Added — Day 1: Evidence Extraction
- URL extraction from message text.
- Indian mobile phone number extraction.
- Domain extraction from URLs.
- Suspicious keyword detection.
- Sensitive credential request detection.
- Centralized message analysis using `analyze_message()`.

### Added — Day 2: Investigation Engine
- Heuristic message risk scoring and classification.
- Multi-message evidence correlation.
- Cross-channel investigation for SMS and Email.
- Correlation scores and explanations.
- Evidence provenance records for domains, phone numbers and URLs.
- Centralized investigation workflow through `investigate_messages()`.

### Added — Day 3: Streamlit Dashboard
- Interactive Streamlit investigation interface.
- Message input and channel selection.
- Individual message risk score and classification display.
- Extracted evidence and risk explanation sections.
- Cross-channel correlation results.
- Evidence source records.
- JSON investigation report download.
- Custom dark glassmorphism interface using CSS.
- Session-state handling for investigation results.

### Added — Day 4: Testing and Documentation
- Manual testing of five scenarios:
  - Harmless message.
  - Suspicious message without a URL.
  - Unrelated messages.
  - Messages sharing a domain but containing different URLs.
  - Empty input validation.
- Verified risk classification and evidence extraction.
- Verified cross-channel correlation and explanations.
- Verified JSON report export.
- Updated README with project features, setup instructions, testing results and limitations.
- Updated development time log.

### Added – Day 5
- Created an automated test suite using Python's built-in `unittest` framework.
- Added six unit tests covering evidence extraction, risk classification, credential detection and cross-channel correlation.
- Verified that messages sharing a domain are correctly correlated.
- Verified that unrelated messages are not incorrectly linked.
- All six automated tests passed successfully.

### Known Limitations
- Risk scores are heuristic indicators, not probabilities.
- Phone number extraction currently focuses on Indian mobile number formats.
- No external URL reputation or threat intelligence service is integrated.
- No OCR or image-based message extraction is implemented.
- Correlation indicates shared evidence, not proof of a common attacker.
- Evidence provenance currently covers domains, phone numbers and URLs.

### Status
Core educational prototype implemented and initial manual testing completed.