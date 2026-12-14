import re
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

import pytest

NOTEBOOK_DIR = Path(__file__).resolve().parents[1] / "notebooks"
URL_PATTERN = re.compile(r"https?://[^\s\"'<>)]" + r"+")


def chapter_notebook_urls() -> list[str]:
    urls = set()
    for notebook_path in sorted(NOTEBOOK_DIR.glob("chapter_*.py")):
        source = notebook_path.read_text(encoding="utf-8")
        urls.update(
            quote(url.rstrip(".,;:"), safe=":/?&=;%#@!$'()*+,.-_~")
            for url in URL_PATTERN.findall(source)
        )
    return sorted(urls)


@pytest.mark.parametrize("url", chapter_notebook_urls(), ids=lambda url: url.split("/", 3)[2:])
def test_chapter_notebook_url_is_accessible(url: str) -> None:
    request = Request(
        url,
        headers={
            "Range": "bytes=0-0",
            "User-Agent": "ThinkPython-uk-link-check/1.0",
        },
    )
    with urlopen(request, timeout=15) as response:
        assert 200 <= response.status < 400
        response.read(1)