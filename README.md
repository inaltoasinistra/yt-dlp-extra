# yt-dlp-extra

Independent extractor plugins for yt-dlp.

## Extractors

- [Facebook Reels](extractors/facebook_reel.py) — Caps filename-safe titles at 120 UTF-8 bytes so long captions work
  with yt-dlp's default filename template.
- [LA7 Play](extractors/la7play.py) — Downloads on-demand episodes from `www.la7play.it`.

When adding, renaming, or removing an extractor, update this list in the same change.

## Install or update

```sh
./install
```

The command copies each `extractors/<name>.py` to
`~/.config/yt-dlp/plugins/<name>/yt_dlp_plugins/extractor/`, using `$XDG_CONFIG_HOME` instead of
`~/.config` when set. Run it again after updating the repository or adding an extractor.

## Check available formats

```sh
yt-dlp -F 'https://www.la7play.it/la-torre-di-babele/puntate/corrado-augias-saluto-di-un-maestro-400224'
```
