# TikTok Upload Workflow

Every generated output folder should include these upload management files:

- `upload_plan.txt`: copy-safe checklist with video path, caption path, thumbnail path, music, volume, and default schedule time.
- `scheduled_status.json`: machine-readable progress tracker for generated, uploaded, music_set, volume_set, scheduled, and verified states.
- `publishing_plan.json`: compatibility summary for the TikTok Studio routine.

Regenerate these files for all existing output folders:

```powershell
py -3 work\create_upload_workflow_files.py
```

Posting routine:

1. Close duplicate TikTok Studio tabs before starting.
2. Use one fresh TikTok Studio upload tab per video.
3. Confirm the editor Save button is visible before adding music.
4. Add `DAI DAI FIFA WORLD CUP 2026` from favorites.
5. Set audio volume to `-11 dB`.
6. Schedule the post, then verify it appears in TikTok Studio Content.
7. Update `scheduled_status.json` after each completed step.

If TikTok Studio automation fails, restart from the first post whose `scheduled_status.json`
entry is not fully complete.
