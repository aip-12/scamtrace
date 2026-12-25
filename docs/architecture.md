# SCAMTRACE — System Architecture

## 1. Overview

SCAMTRACE follows a modular architecture in which digital evidence passes through multiple processing stages before generating an investigation report.

## 2. System Workflow

Evidence Input → Indicator Extraction → Suspicious Pattern Analysis → Evidence Correlation → Explainable Results → Report Generation

## 3. Main Components

### 3.1 Evidence Input
Accepts sample evidence such as:
- SMS messages
- Email content
- Suspicious URLs

### 3.2 Indicator Extraction
Extracts relevant information:
- URLs and domains
- Phone numbers
- Suspicious keywords
- Other identifiable indicators

### 3.3 Suspicious Pattern Analysis
Uses predefined rules to examine evidence for suspicious characteristics.

### 3.4 Evidence Correlation
Compares extracted indicators from multiple evidence items to identify shared information and possible relationships.

### 3.5 Explainable Results
Provides understandable reasons for suspicious classifications and identified connections.

### 3.6 Report Generation
Produces a structured summary of evidence, findings and relationships.

## 4. Planned Project Structure

- `src/main.py` — Main application entry point.
- `src/extractor.py` — Indicator extraction.
- `src/analyzer.py` — Suspicious pattern analysis.
- `src/correlator.py` — Evidence correlation.
- `docs/` — Project documentation.
- `data/` — Sample evidence.
- `reports/` — Investigation reports.
- `tests/` — Test cases.

## 5. Processing Flow

1. User submits sample digital evidence.
2. The system identifies its evidence type.
3. Relevant indicators are extracted.
4. Detection rules analyse suspicious characteristics.
5. Indicators are compared across evidence items.
6. Related evidence is connected where matching indicators exist.
7. Findings and explanations are displayed.
8. An investigation report is generated.

## 6. Initial Implementation Approach

The first prototype will use Python and rule-based analysis. Each module will be developed and tested separately before being integrated