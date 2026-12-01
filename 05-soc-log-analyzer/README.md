# SOC Log Analyzer
Run sample data: `python analyzer.py`
Run an authorized log: `python analyzer.py /path/to/auth.log`
Parses common SSH success/failure messages, counts failures per source IP and alerts at three or more failures in the file. Exports JSON and CSV.
Interview: explain authentication events, thresholds, false positives, time windows, and what context an analyst needs before deciding an event is malicious. The parser does not support every log format; threshold applies to the whole file, not a rolling time window. Sample IPs are documentation-only addresses.
