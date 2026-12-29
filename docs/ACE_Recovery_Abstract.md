# ACE Recovery
Hacknovate 8.0 · Healthcare

## Problem
Between visits, people recovering at home may need to recall both how they felt throughout the week and when they completed dialysis. Separate notes make it difficult to reconstruct that timeline.

## Prototype
ACE Recovery combines a daily checklist, a brief check-in and a dialysis session log in a single dashboard. Users rate mood, energy and pain, then switch between seven-day charts to review each measure. A missing entry appears as a dash. Users can record multiple hemodialysis or peritoneal dialysis sessions per day, correct their duration and review a rolling count and total minutes. The goal is to help people prepare for conversations with their care team.

## Demonstration
Save a fictional check-in, switch to the pain chart, then log a 240-minute sample session. Edit it to 180 minutes and check that the total changes while the session count stays the same.

## Technology and limits
Python serves HTML, CSS, JavaScript and SVG. Browser local storage retains the sample entries. Playwright tests exercise the mobile and desktop workflows in Chromium. This prototype uses fictional data only. It does not monitor patients, recommend treatment or assess dialysis adequacy.

[Source code](https://github.com/corwinlim/ACE_Recovery)
