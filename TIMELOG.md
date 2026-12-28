# SCAMTRACE — Development Time Log

This document records the development activities, implementation progress, challenges, testing and milestones achieved during the SCAMTRACE project.

## Day 1 — Project Setup and Evidence Extraction

**Date:** 25 December 2026

### Completed Activities
- Created and configured the public GitHub repository.
- Cloned the repository to the local system.
- Verified the GitHub remote connection.
- Confirmed Python 3.13 installation.
- Created the initial project folder structure.
- Configured `.gitignore`.
- Prepared initial project documentation.
- Developed the evidence extraction engine.
- Implemented URL, phone number, domain and suspicious keyword extraction.
- Added sensitive credential request extraction.
- Combined the extraction functions into `analyze_message()`.
- Tested the extraction engine using sample messages.
- Committed and pushed the completed work to GitHub.

### Challenges
- Resolved local repository navigation issues.
- Addressed Python import and project directory issues.

### Time Spent
Approximately 2 hours.

### Status
Day 1 development completed.

---

## Day 2 — Investigation and Evidence Correlation

**Date:** 26 December 2026

### Completed Activities
- Implemented message risk analysis and risk classification.
- Developed evidence comparison and multi-message correlation.
- Added cross-channel detection for SMS and Email.
- Implemented correlation scoring with human-readable explanations.
- Added evidence provenance for domains, phone numbers and URLs.
- Developed the central investigation workflow in `investigator.py`.
- Tested the complete investigation engine using synthetic SMS and Email messages.
- Verified shared domain and phone number detection across communication channels.
- Updated project development documentation.
- Committed and pushed the completed investigation engine to GitHub.

### Testing Result
Successfully identified shared technical indicators across SMS and Email messages and traced extracted indicators back to their original message sources.

### Challenges
- Resolved Python indentation errors while integrating evidence provenance.
- Verified the integration of individual investigation modules.

### Status
Day 2 core investigation engine completed.

---

## Day 3 — Streamlit Dashboard Development

**Date:** 27 December 2026

### Completed Activities
- Installed and configured Streamlit.
- Created the main application interface in `app.py`.
- Integrated the investigation engine with the dashboard.
- Developed a dark glassmorphism-inspired interface using CSS.
- Added message input and communication channel selection.
- Displayed individual message risk scores and explanations.
- Added extracted evidence sections.
- Implemented cross-channel correlation result display.
- Added evidence source record display.
- Implemented JSON investigation report download.
- Added session state to preserve investigation results.
- Tested the application using sample messages.
- Verified the downloaded JSON investigation report.

### Challenges
- Resolved Streamlit HTML and CSS rendering issues.
- Corrected virtual environment and package execution issues.
- Improved the dashboard presentation and result display.

### Testing Result
Successfully launched the dashboard, analysed multiple messages and generated a structured JSON investigation report.

### Status
Day 3 dashboard implementation completed.

---

## Day 4 — Testing, Validation and Documentation

**Date:** 28 December 2026

### Completed Activities
- Performed manual testing using five different scenarios.
- Tested harmless messages to verify low-risk classification.
- Tested suspicious messages without URLs.
- Tested unrelated messages to verify that false cross-channel connections were avoided.
- Tested messages containing the same domain but different URL paths.
- Tested empty input validation.
- Verified risk scores, extracted indicators and correlation explanations.
- Updated the project README with implemented features, installation instructions, testing results and limitations.
- Reviewed the application behaviour and investigation output.

### Testing Summary

| Test Scenario | Result |
|---|---|
| Harmless message | Passed |
| Suspicious message without URL | Passed |
| Unrelated messages | Passed |
| Same domain, different URLs | Passed |
| Empty input validation | Passed |

### Challenges
- Resolved virtual environment activation issues.
- Verified the correct Python interpreter and Streamlit installation.
- Reviewed local Git repository status before preparing final changes.

### Status
Core manual testing completed. Final documentation and GitHub synchronisation pending.

---

## Project Development Summary

SCAMTRACE progressed from an initial Python evidence extraction engine to an integrated cybersecurity investigation prototype.

The completed prototype includes:
- Evidence extraction.
- Heuristic threat risk assessment.
- Explainable risk classification.
- Cross-channel evidence correlation.
- Evidence provenance for technical indicators.
- Interactive Streamlit dashboard.
- JSON investigation report generation.

**Overall Status:** Working educational prototype with core implementation and initial manual testing completed.

**Final Pending Activities:** Complete remaining documentation, verify Git changes and synchronise the final project version with GitHub.