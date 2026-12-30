# Windows Event ID 4625 Investigation Report

## 1. Incident Overview

- Investigation Type: Windows Authentication Failure
- Log Source: Windows Security Event Log
- Event ID: 4625
- Computer: HETSHREE
- Severity: Low / Informational
- Status: Investigated
- Tool: Windows Event Viewer

## 2. Event Details

- Total Events Observed: 4
- Date: 30 December 2026
- Observed Time Range: 18:48:38–18:48:43
- Logon Type: 2 (Interactive)
- Subject Account: HETSHREE$
- Target Account: Not identified
- Process Name: C:\Windows\System32\svchost.exe
- Source IP: 127.0.0.1
- Authentication Package: Negotiate

## 3. Failure Information

- Status: 0xC000006D
- Sub Status: 0xC0000380
- Failure Reason: An error occurred during logon.

## 4. Investigation Findings

1. Four failed authentication events were observed.
2. All events were recorded on the local computer HETSHREE.
3. The source IP was 127.0.0.1, indicating localhost.
4. The recorded process was svchost.exe.
5. The target username was not available in the event.
6. No external source IP was identified in this event.

## 5. Risk Assessment

Classification: Suspicious authentication activity requiring further investigation.

The available evidence does not establish an external brute-force attack or identify the account involved.

## 6. Recommended Actions

- Correlate the events with nearby Windows Security events.
- Review related service and application logs.
- Investigate the process and associated Windows service.
- Check whether similar events continue occurring.
- Review successful authentication events around the same time.

## 7. Conclusion

Four Event ID 4625 records were observed within approximately five seconds.

The events originated from localhost and referenced svchost.exe.

The available information is insufficient to confirm malicious activity. Further event correlation is recommended.

## 8. Evidence

Source: Windows Event Viewer
Log: Windows Security
Event ID: 4625
Computer: HETSHREE
Evidence: Windows Event Viewer screenshot and event details.
