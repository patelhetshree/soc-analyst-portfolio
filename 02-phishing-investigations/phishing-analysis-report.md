# Phishing URL Investigation Report

## 1. Incident Overview

- Investigation Type: Phishing URL Analysis
- Severity: Medium – Requires Further Investigation
- Status: Analysed
- Analyst: SOC Analyst Trainee
- Analysis Tool: VirusTotal
- Analysis Date: 30 December 2026

## 2. URL Details

- Suspicious URL: `https://fgn-nersi.pages.dev/#1798563012842`
- Domain: `fgn-nersi.pages.dev`
- IP Address: `172.66.46.238`
- HTTP Status: 200
- Content Type: text/html; charset=utf-8

## 3. VirusTotal Detection Results

- Total Security Vendors: 93
- Malicious/Suspicious Detections: 5
- Remaining Vendors Without a Malicious Verdict: 88
- Community Score: 5
- VirusTotal Classification Tags:
  - Phishing
  - Trackers
  - External Resources

## 4. Security Vendor Findings

The following results were visible in the VirusTotal report:

| Security Vendor | Detection |
|---|---|
| alphaMountain.ai | Malicious |
| Forcepoint ThreatSeeker | Malicious |
| Fortinet | Malware |
| LevelBlue | Phishing |
| Webroot | Malicious |
| Abusix | Clean |
| Acronis | Clean |
| ADMINUSLabs | Clean |

## 5. Investigation Findings

1. Five security vendors flagged the URL.
2. LevelBlue classified the URL as phishing.
3. Fortinet classified it as malware.
4. Other security vendors reported a clean result.
5. The website returned HTTP status 200 during analysis.
6. The VirusTotal report included phishing and tracker classification tags.

The difference in vendor results indicates that the URL requires further investigation.

## 6. Risk Assessment

Risk Level: Medium – Suspicious URL.

Reason:
Multiple security vendors identified potentially malicious activity. However, the URL has not been independently confirmed as a phishing website.

## 7. Recommended SOC Actions

- Block the URL if confirmed malicious.
- Check whether employees accessed the URL.
- Review proxy and DNS logs.
- Investigate any credentials submitted to the website.
- Search for related indicators of compromise.
- Monitor for additional malicious activity.

## 8. Conclusion

VirusTotal identified 5 detections out of 93 security vendors for the investigated URL.

The URL received multiple malicious and phishing classifications.

The findings indicate potential phishing or malicious activity and warrant further investigation before making a final determination.

## 9. Evidence

Source: VirusTotal URL Analysis

Evidence: Screenshot of the VirusTotal detection results.

Dataset: Actual VirusTotal scan results captured on 30 December 2026.

## 8. Conclusion
Pending investigation.
