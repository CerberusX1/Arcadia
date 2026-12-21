# Arcadia

## Adding a new game version to the "What's New" page

Write the version in the game's `CHANGELOG.md`, then run `py _tools/update_whats_new.py` in this folder.
It copies every version from the changelog into `_data/unearthed_versions.json`; the What's New page and the game page both read that file, so never edit it by hand.
Read the notes it prints (entries with links or email addresses are left out), then commit and push to put it on the live site.
