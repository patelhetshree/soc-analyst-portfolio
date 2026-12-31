# Splunk Investigation Evidence

## Overview

This document contains screenshots captured during the practical Splunk Enterprise investigation.

All screenshots were captured during the setup, Windows Event Log collection, authentication investigation, and alert configuration process.

## Evidence 1: Splunk Installation

Shows the Splunk Enterprise environment running on Windows.

## Evidence 2: Splunk Internal Events

Shows internal Splunk events confirming that the Splunk service is operational.

## Evidence 3: Windows Event Log Collection

Shows successful ingestion of Windows Security, System, and Application logs.

## Evidence 4: Failed Login Investigation

Shows Windows Event ID 4625 events identified using Splunk SPL.

## Evidence 5: Brute-Force Detection Query

Shows the SPL query used to group failed authentication attempts into fifteen-minute windows.

## Evidence 6: Splunk Alert Configuration

Shows the scheduled alert configured to detect repeated failed Windows logins.

## Evidence 7: Alert Verification

Shows the saved alert and its configuration in Splunk.

## Final Notes

The investigation used controlled authentication testing on a personal Windows computer.

The observed failed login events should not be classified as a confirmed attack without additional supporting evidence.
