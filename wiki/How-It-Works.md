# How the listing is built

Each project publishes its own listing and package zips on its own site. `tools/build.py` reads every listing named in `sources.json` and combines them into one `vpm.json`, leaving every download where its project put it.

- The **Pages** workflow runs it on every push and every hour, so a new release appears here within the hour.
- If any listing can't be read, the run fails and the last good listing stays up. It never publishes a half-empty list.
- This listing's id is `xyz.etworks.vpm`, different from each project's own listing, so VCC accepts it alongside them.

**To add a project,** add its listing's address to `sources.json`. To try it locally, run `python3 tools/build.py`, then open `_site/`.
