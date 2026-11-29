from typing import Any

from yt_dlp.extractor import facebook
from yt_dlp.utils import sanitize_filename


class FacebookReelTitleIE(facebook.FacebookReelIE):
    IE_NAME = 'facebook:reel:title'
    _TESTS = [{
        'url': 'https://www.facebook.com/reel/1464163331910146',
        'info_dict': {'id': '1464163331910146', 'ext': 'mp4', 'title': str},
    }]

    @staticmethod
    def filename_title(caption: str | None, video_id: str) -> str:
        title = sanitize_filename(' '.join((caption or '').split()), restricted=False)
        # Facebook can use the entire caption as the title, making yt-dlp's default filename too long to create.
        # Limit bytes rather than characters so even emoji-heavy titles leave room for IDs and download suffixes.
        short_title = title.encode('utf-8')[:120].decode('utf-8', errors='ignore')
        if len(short_title) < len(title) and not title[len(short_title)].isspace() and ' ' in short_title:
            short_title = short_title.rsplit(' ', 1)[0]
        return short_title.strip(' .') or f'Facebook Reel {video_id}'

    def _real_extract(self, url: str) -> dict[str, Any]:
        watch = super()._real_extract(url)
        info = self._downloader.extract_info(watch['url'], download=False, ie_key=watch['ie_key'], process=False)
        caption = info.get('title')
        if caption and not info.get('description'):
            info['description'] = caption
        info['title'] = self.filename_title(caption, watch['id'])
        return info
