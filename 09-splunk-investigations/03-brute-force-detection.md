# Brute-Force Detection Using Splunk SPL

## 1. Objective

Develop a Splunk detection query to identify multiple failed Windows authentication attempts within a five-minute time window.

## 2. Detection Source

- Log Source: Windows Security
- Sourcetype: WinEventLog:Security
- Index: main
- Event ID: 4625

## 3. Detection Query

```spl
index=main sourcetype="WinEventLog:Security" EventCode=4625
| bin _time span=5m
| stats count as failed_attempts values(Account_Name) as accounts by _time host Source_Network_Address
| where failed_attempts >= 4
| sort - failed_attempts
```

## 4. Detection Logic

1. Searches for failed Windows login events.
2. Groups events into five-minute windows.
3. Counts failed authentication attempts by host and source IP.
4. Displays groups with five or more failed attempts.
5. Sorts results by the highest number of failures.

## 5. Detection Threshold

**Threshold:** 4 or more failed login attempts within 5 minutes.

This threshold is intended to identify potentially suspicious repeated authentication failures.

## 6. False Positive Considerations

- Users entering incorrect passwords repeatedly.
- Applications using outdated credentials.
- Misconfigured services.
- Legitimate administrative activity.

## 7. SOC Analyst Conclusion

Developed a basic authentication failure detection using Splunk SPL.

The detection provides a starting point for identifying potential brute-force activity. Additional investigation and event correlation are necessary before classifying activity as malicious.
