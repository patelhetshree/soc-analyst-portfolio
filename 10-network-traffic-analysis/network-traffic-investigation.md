# Network Traffic Analysis Investigation

## 1. Objective
Analyse captured network traffic using Wireshark and understand DNS, TCP and HTTP communication.

## 2. Tools Used
- Wireshark
- Windows
- Npcap

## 3. Investigation Activities

### 3.1 Network Traffic Capture
Captured network packets from the local network interface using Wireshark.

### 3.2 DNS Analysis
Applied the display filter `dns` to identify DNS queries and responses.

Inspected DNS query details, including requested domain names.

### 3.3 TCP Analysis
Applied the display filter `tcp` to inspect TCP communication.

Reviewed:
- Source and destination ports
- Sequence and acknowledgment numbers
- TCP flags

### 3.4 HTTP Analysis
Applied the display filter `http` to identify HTTP packets.

Inspected:
- Request method
- Request URI
- Host
- User-Agent

## 4. Findings
- DNS packets were observed and inspected.
- TCP packets were observed and inspected.
- HTTP packets were observed and inspected.
- No malicious activity is confirmed by this basic protocol inspection alone.

## 5. Conclusion
This investigation provided practical experience in packet capture, protocol filtering and network traffic inspection using Wireshark.

## 6. Evidence
Screenshots will be stored in the `screenshots` folder.
