
# Windows Brute Force Detection

## Objective
Detect repeated failed Windows authentication attempts.

## Log Source
Windows Security Event Log

## Event ID
4625 - Failed Logon

## Detection Logic
Identify accounts with 5 or more failed
authentication attempts within 5 minutes.

## KQL Detection Query

DeviceLogonEvents
| where Timestamp > ago(24h)
| where ActionType == "LogonFailed"
| summarize FailedAttempts = count()
    by AccountName, DeviceName,
       bin(Timestamp, 5m)
| where FailedAttempts >= 5
| order by FailedAttempts desc

## Investigation Steps

1. Identify the affected account.
2. Review the device involved.
3. Examine the event timestamps.
4. Investigate the source IP if available.
5. Check for successful logins after failures.

## MITRE ATT&CK
T1110 - Brute Force

## Expected Outcome
Generate an alert when repeated failed
authentication activity meets the threshold.

## Validation
Pending testing with sample data.
