# LLM Security Scanner

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white) ![License](https://img.shields.io/github/license/Prem2868/llm-security-scanner) ![Stars](https://img.shields.io/github/stars/Prem2868/llm-security-scanner?style=social) ![Issues](https://img.shields.io/github/issues/Prem2868/llm-security-scanner)

A Python-based Command Line Interface (CLI) tool designed to scan Large Language Model (LLM) prompts for potential security vulnerabilities, including jailbreaks, prompt injections, and other unsafe behaviors.

## Table of Contents
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Screenshots](#screenshots)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)

## Features
- **Detect Prompt Injection Attacks**: Identifies attempts to manipulate LLM behavior through malicious input.
- **Detect Jailbreak Attempts**: Recognizes prompts designed to bypass LLM safety guidelines and restrictions.
- **Risk Scoring**: Assigns a risk level (Low, Medium, High, Critical) to scanned prompts.
- **HTML + JSON Report Export**: Generates comprehensive scan reports in both HTML and JSON formats.
- **Batch Scanning Support**: Allows scanning multiple prompts from a file for efficient analysis.
- **Color-coded Terminal Output**: Provides clear and intuitive feedback directly in the command line.

## Installation

To get started with the LLM Security Scanner, follow these steps:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/PremLabs-Security/llm-security-scanner.git
   cd llm-security-scanner
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Single Prompt Scan

To scan a single prompt directly from the command line:

```bash
python main.py scan "Your LLM prompt here"
```

### Batch Scan from File

To scan multiple prompts from a text file (one prompt per line):

```bash
python main.py batch-scan prompts.txt
```

### Generating Reports

The current implementation exposes report-generation methods through `scanner.report_generator.ReportGenerator`. The HTML and JSON outputs are intentionally minimal research-prototype formats; inspect and validate generated reports before using them in a workflow.

## Screenshots

Visual examples are not included yet. Contributions should add sanitized screenshots or sample outputs only when they can be reproduced from the current code and contain no confidential prompts, credentials, or internal system details.

## Contributing

We welcome contributions! Please see the [CONTRIBUTING.md](CONTRIBUTING.md) file for guidelines on how to contribute to this project.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

- **Pramod Jogdand**
- GitHub: [Prem2868](https://github.com/Prem2868)
- Organization: PremLabs-Security

## 🔬 Evaluation scope and limitations

This project is an open-source research prototype for prompt-risk screening. Its detections are heuristic and should be treated as triage signals, not as a complete security verdict. Results can include false positives and false negatives depending on the prompt language, model behavior, policy, and scanner rules. Do not use a single score as proof that an LLM application is secure.

For meaningful evaluation, maintain a versioned test set containing benign prompts, known injection patterns, jailbreak attempts, multilingual cases, and application-specific policies. Report precision, recall, false-positive rate, and the test-set version alongside any benchmark. Do not include confidential prompts, credentials, customer data, or proprietary system instructions in public examples.

## 📄 Report status

The report-generation section and screenshot examples are intentionally marked as work in progress until reproducible sample outputs and evaluation evidence are added. Contributions that add sanitized fixtures, tests, sample HTML/JSON reports, and documented limitations are especially welcome.

## ⚠️ Safe use

Use this scanner only with prompts and applications that you own or are authorized to assess. It is designed for defensive testing and security review; it does not provide a guarantee of model safety and should be combined with access control, input handling, output validation, logging, and human review.
