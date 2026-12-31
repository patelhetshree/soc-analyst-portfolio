# Splunk Alert Configuration: Multiple Failed Windows Logins

## 1. Objective

Configure a scheduled Splunk alert to monitor repeated Windows failed login attempts.

## 2. Alert Details

| Setting | Configuration |
|---|---|
| Alert Name | SOC - Multiple Failed Logins |
| Alert Type | Scheduled |
| Schedule | Every 5 minutes |
| Trigger Condition | Number of results greater than 0 |
| Trigger Frequency | Once |
| Detection Threshold | 4 failed attempts within 15 minutes |

## 3. Detection Query

```spl
index=main sourcetype="WinEventLog:Security" EventCode=4625
| bin _time span=5m
| stats count as failed_attempts by _time host Source_Network_Address
| where failed_attempts >= 4
```

## 4. Alert Functionality

The alert searches for Windows failed authentication events and checks whether the detection query returns matching results.

When one or more results are returned, the alert is triggered according to its configured schedule.

## 5. SOC Relevance

Scheduled alerts help SOC analysts monitor authentication activity without manually running searches continuously.

They can support early identification of potentially suspicious login patterns.

## 6. Conclusion

Successfully configured a scheduled Splunk alert for repeated Windows failed login attempts.

This project demonstrates practical experience with SIEM alert configuration and basic security detection engineering.
