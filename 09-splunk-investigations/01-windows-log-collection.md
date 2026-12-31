# Windows Event Log Collection Using Splunk

## 1. Objective

Configure Splunk Enterprise to collect Windows Event Logs for security monitoring and investigation.

## 2. Configuration

Opened Splunk Settings and navigated to Data Inputs.

Configured Local Event Log Collection and selected the following Windows logs:

- Security
- System
- Application

Selected the `main` index for log collection.

## 3. Log Collection Verification

Used the following SPL query:

```spl
index=main
| stats count by sourcetype
| sort - count
```

## 4. Results

Splunk successfully indexed Windows Event Logs.

| Sourcetype | Events observed |
|---|---:|
| WinEventLog:Application | 9,030 |
| WinEventLog:Security | 9,030 |
| WinEventLog:System | 9,030 |
| **Total** | **27,090** |

## 5. Conclusion

Successfully configured Splunk to collect Windows Security, System, and Application logs.

This established the data source required for Windows security monitoring and authentication investigations.
