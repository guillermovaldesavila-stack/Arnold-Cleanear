# Arnold-Cleanear
What it does: Queries the scene for all aiOptions, aiAOVDriver, and aiAOVFilter nodes (including duplicates and namespaces), unlocks and deletes them safely, and calls mtoa.core.createOptions() to rebuild fresh global Arnold nodes.   
Requirements: Autodesk Maya with Arnold (MtoA) installed.
Caveat: Destructive to existing render settings and AOV driver/filter setups—run on a backup or before reconfiguring AOVs.
