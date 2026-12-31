# Splunk SIEM Investigations

## Project Overview

This project demonstrates practical Security Operations Center (SOC) skills using Splunk Enterprise.

The objective is to collect Windows Event Logs, investigate authentication events, write SPL detection queries, and configure security alerts.

## Tools and Technologies

- Splunk Enterprise
- Windows 11
- Windows Event Viewer
- Windows Security Logs
- Search Processing Language (SPL)

## Project Activities

1. Installed and configured Splunk Enterprise.
2. Explored Splunk indexes and internal events.
3. Configured Windows Event Log collection.
4. Collected Security, System, and Application logs.
5. Investigated Windows failed login events (Event ID 4625).
6. Created SPL queries to identify repeated failed logins.
7. Configured a scheduled alert for multiple failed login attempts.
8. Documented investigation findings and detection logic.

## Investigation

**Main use case:** Detection of multiple failed Windows login attempts.

**Windows Event ID:** 4625

**Detection threshold:** 5 or more failed attempts within 5 minutes.

## Screenshots

Screenshots documenting the setup, log collection, investigation, and alert configuration are available in the `screenshots` folder.

## Learning Outcomes

- SIEM fundamentals
- Windows Event Log analysis
- SPL query writing
- Authentication monitoring
- Security alert configuration
- Basic detection engineering
