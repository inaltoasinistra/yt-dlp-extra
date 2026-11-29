# yt-dlp-extra

Independent extractor plugins for yt-dlp. `la7play.py` supports on-demand episode pages on `www.la7play.it`.
`facebook_reel.py` gives Facebook Reels filename-safe titles capped at 120 UTF-8 bytes so long captions can download
with yt-dlp's default filename template.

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
