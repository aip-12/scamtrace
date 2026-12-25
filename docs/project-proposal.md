# SCAMTRACE — Project Proposal

## 1. Project Title

An Explainable Cross-Channel Digital Scam Investigation and Evidence Correlation System.

## 2. Introduction

Digital scams increasingly use multiple communication channels, including SMS, emails, phone calls and fraudulent websites. Investigating these activities requires examining different pieces of evidence and identifying possible relationships between them.

SCAMTRACE is a Python-based cybersecurity prototype designed to assist with this investigation process through automated indicator extraction, suspicious pattern analysis and cross-channel evidence correlation.

## 3. Problem Statement

Existing basic scam detection approaches often examine individual messages, phone numbers or URLs independently.

This can make it difficult for investigators to identify relationships between multiple suspicious activities.

The project aims to explore how evidence from different communication channels can be analysed together to identify possible connections and provide understandable explanations.

## 4. Objectives

1. Accept digital evidence from multiple communication channels.
2. Extract indicators such as URLs, domains, phone numbers and suspicious keywords.
3. Analyse evidence for suspicious characteristics.
4. Identify shared indicators across different evidence items.
5. Explain the reasons behind identified suspicious patterns and connections.
6. Generate structured investigation reports.

## 5. Proposed Methodology

The proposed system will follow these stages:

1. Evidence Collection — Accept sample SMS, email and URL evidence.
2. Data Extraction — Extract relevant indicators from the submitted evidence.
3. Pattern Analysis — Apply rule-based checks to identify suspicious characteristics.
4. Evidence Correlation — Compare extracted indicators across evidence items.
5. Explainability — Display the reasons behind each finding and connection.
6. Reporting — Generate a structured investigation summary.

## 6. Technology Stack

- Python 3.13
- Visual Studio Code
- Streamlit
- Git and GitHub

## 7. Expected Outcome

A working prototype that can analyse sample digital evidence, identify suspicious indicators, correlate related evidence and generate understandable investigation results.

## 8. Project Scope and Limitations

The initial prototype will use controlled sample datasets and rule-based analysis. It will not independently establish criminal activity or replace professional cybercrime investigations.

## 9. Future Scope

- Integration with verified threat-intelligence sources.
- Improved detection using machine learning.
- Additional evidence formats.
- More advanced relationship visualisation.
- Secure evidence storage and investigation history.

## 10. Educational Purpose

This project is intended to demonstrate practical learning in Python programming, cybersecurity concepts, data analysis, evidence correlation and software development.