# Maya Arnold Scene Cleaner

A lightweight Python utility for Autodesk Maya (MtoA) that resolves corrupted, duplicated, or namespaced Arnold render nodes by safely unlocking, removing, and regenerating global options.

## The Problem
When referencing assets or importing older scenes in Maya, duplicate or locked `aiOptions`, `aiAOVDriver`, and `aiAOVFilter` nodes can break Render Settings or prevent Arnold from launching properly.

## How It Works
1. Queries the active scene for all `aiOptions`, `aiAOVDriver`, and `aiAOVFilter` nodes (including duplicates and namespaces).
2. Unlocks locked nodes (`cmds.lockNode`) and safely deletes them with exception handling.
3. Calls `mtoa.core.createOptions()` to regenerate a clean set of global Arnold nodes.

## Usage
1. Open the **Script Editor** in Maya (Python tab).
2. Paste or load `clean_arnold.py`.
3. Execute the script. Check the console output for removed nodes and confirmation.

> **Warning:** This removes existing render settings and AOV driver/filter configurations. Save a backup before running on a production scene.

## Requirements
* Autodesk Maya
* Arnold for Maya (MtoA)
