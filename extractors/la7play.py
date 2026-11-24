from typing import Any

from yt_dlp.extractor.common import InfoExtractor
from yt_dlp.utils import ExtractorError, int_or_none, url_or_none


class La7PlayIE(InfoExtractor):
    _VALID_URL = r'https?://(?:www\.)?la7play\.it/[^/?#]+/puntate/[^/?#]+-(?P<id>\d+)(?:[/?#]|$)'
    _TESTS = [{
        'url': 'https://www.la7play.it/la-torre-di-babele/puntate/corrado-augias-saluto-di-un-maestro-400224',
        'info_dict': {'id': '400224', 'ext': 'mp4', 'title': 're:Corrado Augias', 'duration': 8734, 'height': 720},
    }, {
        'url': 'https://www.la7play.it/la-torre-di-babele/puntate/la-torre-di-babele-17-09-2026-393115',
        'info_dict': {'id': '393115', 'ext': 'mp4', 'title': 're:Finimondo', 'duration': 5215, 'height': 720},
    }]

    @staticmethod
    def _master_url(host: str | None, upload: dict[str, Any]) -> str:
        if upload.get('cf_old_entry_id') is not None:
            raise ExtractorError('Legacy LA7 Play entries are not supported', expected=True)
        paths = []
        for item in (upload.get('cf_remote_url') or '').split(','):
            path = item.strip().lstrip('/')
            if not path.endswith('.mp4'):
                raise ExtractorError('Missing or unsupported LA7 Play rendition path', expected=True)
            paths.append('/nk/' + path.removeprefix('nk/').removesuffix('.mp4'))
        if not url_or_none(host):
            raise ExtractorError('Missing LA7 Play CDN hostname')
        # Both outer commas are part of the CDN's multi-rendition playlist syntax.
        return f'{host.rstrip("/")}/local/hls/,{",".join(paths)},.mp4.urlset/master.m3u8'

    def _real_extract(self, url: str) -> dict[str, Any]:
        video_id = self._match_id(url)
        webpage = self._download_webpage(url, video_id)
        components = self._search_nextjs_v13_data(webpage, video_id)
        for props in components.values():
            video = props.get('videoData')
            if isinstance(video, dict) and str(video.get('id')) == video_id:
                break
        else:
            raise ExtractorError(f'Could not find player data for episode {video_id}')
        if video.get('drm'):
            self.report_drm(video_id)
        upload = video.get('uploadVideo') or {}
        master_url = self._master_url((props.get('playerSettings') or {}).get('hostnameCdn'), upload)
        formats, subtitles = self._extract_m3u8_formats_and_subtitles(master_url, video_id, 'mp4', m3u8_id='hls')
        return {
            'id': video_id,
            'title': video.get('title') or self._og_search_title(webpage),
            'duration': int_or_none(upload.get('cf_duration')),
            'formats': formats,
            'subtitles': subtitles,
        }
