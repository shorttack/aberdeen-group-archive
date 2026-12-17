# alias-maps

Per-vendor entity alias maps. The masters carry several entity IDs for the same company (Oracle, Informix and Computer Associates each have six or more); each map lists the IDs that resolve to one canonical entity, so longitudinal studies count a vendor once.

One file per cluster: `entity_alias_map_v1_<cluster>_only.csv` (SAP, Oracle, Sybase, Informix, Ingres, Computer Associates, NCR, Software AG, IBM DB2, CCA). Maps are records of alias decisions; they do not change the masters. See the `kastner-longitudinal-study-builder` skill in `_skills/` for how they are built and used.
