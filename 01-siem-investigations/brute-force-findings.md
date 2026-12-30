
# Brute Force Attack Investigation

## 1. Objective
Identify suspicious login activity using authentication logs.

## 2. Investigation Findings
- Target username: admin
- Source IP: 192.168.1.50
- Failed login attempts: 6
- Successful login: Yes
- Target device: WIN-SERVER01

## 3. Analysis
Multiple failed login attempts were detected
from the same source IP, followed by a
successful login.

This activity may indicate a brute-force
attack and requires further investigation.

## 4. Severity
Medium - Pending further investigation.

## 5. Recommended Actions
- Verify whether the successful login was legitimate.
- Investigate the source IP.
- Review additional authentication logs.
- Reset credentials if compromise is confirmed.
- Enable account lockout and MFA policies.

## 6. Conclusion
Suspicious authentication activity was identified.
Further investigation is required to determine
whether the account was compromised.

## 7. Data Source
Simulated authentication logs created for
cybersecurity portfolio practice.
