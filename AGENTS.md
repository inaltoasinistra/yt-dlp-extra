# Working on yt-dlp-extra

- Put each yt-dlp extractor plugin in `extractors/<name>.py`. The `install` script discovers these files by name.
- Update the Extractors list in `README.md` whenever a plugin is added, renamed, or removed.
- Add regression tests under `tests/`. From the repository root, run `python -m unittest discover -s tests`
  with a Python interpreter that has `yt_dlp` installed.
- To check plugin discovery without changing the user's installation, run `./install` with `XDG_CONFIG_HOME`
  set to a temporary directory, then use the same environment for `yt-dlp`.
