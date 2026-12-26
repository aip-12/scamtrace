# SCAMTRACE — Development Time Log

This document records the actual development activities, time spent, challenges and progress made during the project.

## Day 1 — Project Setup

**Date:** 25 December 2026

### Completed Activities
- Created a public GitHub repository.
- Cloned the repository to the local system.
- Verified GitHub remote connection.
- Confirmed Python 3.13 installation.
- Created the initial project folder structure.
- Prepared the project README.

### Challenges
- Resolved local repository folder navigation.
- Verified the existing README file instead of creating a duplicate.

### Time Spent
To be updated with actual working time.

### Status
Foundation setup in progress.
### Day 1 – 25 December 2026

**Completed:**
- Set up the SCAMTRACE GitHub repository.
- Created project documentation and folder structure.
- Configured `.gitignore`.
- Developed the initial evidence extraction engine.
- Implemented URL, phone number, domain, and suspicious keyword extraction.
- Combined all extractors into `analyze_message()`.
- Tested the combined function with sample messages.
- Committed and pushed the code to GitHub.

**Time spent:** [approximately 2 hours]
**Challenges:** Resolved Python import and project directory issues.
**Status:** Day 1 development completed.

### Day 2 – Investigation and Evidence Correlation

**Completed:**
- Implemented message risk analysis and risk classification.
- Developed evidence comparison and multi-message correlation.
- Added cross-channel detection for SMS and Email.
- Added correlation scores and human-readable explanations.
- Implemented evidence provenance for domains, phone numbers and URLs.
- Tested the complete investigation workflow using sample SMS and Email messages.

**Testing result:** Successfully identified shared domain and phone number across SMS and Email, with source-level evidence tracking.

**Challenges:** Resolved Python indentation errors while integrating evidence provenance.

**Status:** Day 2 core investigation engine completed.