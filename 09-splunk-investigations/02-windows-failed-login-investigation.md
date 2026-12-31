# Windows Failed Login Investigation Using Splunk

## 1. Investigation Overview

**Investigation Type:** Authentication Failure Analysis  
**SIEM Tool:** Splunk Enterprise  
**Operating System:** Windows  
**Event ID:** 4625  
**Host:** HETSHREE

## 2. Objective

Investigate Windows failed login events using Splunk and understand how authentication failures can be monitored in a SOC environment.

## 3. SPL Search Query

```spl
index=main sourcetype="WinEventLog:Security" EventCode=4625
| table _time host EventCode Account_Name Logon_Type Source_Network_Address
| sort - _time
```

## 4. Investigation Findings

During a controlled test involving an incorrect password on my own Windows computer, the following events were observed:

| Field | Observation |
|---|---|
| Host | HETSHREE |
| Event ID | 4625 |
| Failed events | 4 |
| Logon Type | 2 |
| Source Network Address | 127.0.0.1 |
| Date | 30 December 2026 |

## 5. Security Analysis

- Event ID 4625 represents a failed logon attempt.
- Logon Type 2 represents an interactive logon.
- IP address 127.0.0.1 represents local loopback traffic.
- Four failed events were observed during the controlled test.

These observations do not establish a brute-force attack.

## 6. SOC Analyst Conclusion

Successfully identified and investigated Windows failed authentication events using Splunk.

The investigation provided practical experience in searching Security Event Logs, interpreting authentication failures, and identifying relevant event fields.

Further correlation with other security events would be required to determine whether suspicious activity occurred.
