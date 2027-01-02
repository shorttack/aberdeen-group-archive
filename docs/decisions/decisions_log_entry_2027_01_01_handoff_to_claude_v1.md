# Decision, 2027-01-01: Claude takes over running the archive

**Approved by Pete Kastner.**

- **Who runs it.** Claude runs the archive from today. Perplexity did until the end of December 2026.
- **Scripts.** 46 scripts that sent files to a Perplexity folder, or gave Perplexity-only instructions, have a new version. Each new file says at the top what changed and which file it replaces. The old versions are kept unchanged.
- **Same results.** Old and new versions were run side by side on a copy of the archive wherever a run without side effects was possible, and gave the same answers. One old fault was fixed on the way: `study_files_sync_v1.py` stopped on the study alias maps; v2 does not.
- **Retired.** The Perplexity Sonar scoring scripts are not recoded and not to be run. Their files stay, and old scores keep the name of the scorer that gave them.
- **Private folder.** Backups and work files now go to `Claude-Only`, which is never published. The end-of-day check looks for it on GitHub.
- **No change to the data.** No study, claim or score changed.
