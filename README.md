# Cyber Security Log Analyzer
EWP prototype prepared with AI assistance for Moghal Shabbir, UEL.

## Purpose
Demonstrate basic defensive security monitoring using synthetic authentication logs.
## Requirements and usage
Python 3, standard library only. Run `python analyzer.py` to produce results.json. Run `python -m unittest -v` to test.
## Design
CSV records are grouped by source IP. Three or more failed logins trigger an alert. The sample uses documentation-only IP addresses.
## Results
Seven events, five failures, one alert. Four automated tests passed in the preparation environment.
## Limitations
No time window, live ingestion, or verification of malicious intent. Shared IPs can cause false positives. Future work: timestamp validation, configurable thresholds and SIEM integration.
