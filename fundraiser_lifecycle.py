"""Apply the fundraiser's retirement rule without requiring a scheduled deploy."""
from datetime import datetime, timezone
from pathlib import Path
import re
from fundraiser_progress import prepare_progress

_source = (Path(__file__).parent / "assets/fundraiser-lifecycle.mjs").read_text()
END_TIME = datetime.fromisoformat(re.search(r'END_TIME = "([^"]+)"', _source)[1].replace("Z", "+00:00"))
SCRIPT = '<script type="module" src="/assets/fundraiser-lifecycle.mjs"></script>'

def has_ended(now=None):
    return (now or datetime.now(timezone.utc)) >= END_TIME

def retire_content(text):
    text = re.sub(r'<dialog\b[^>]*id="fundraiser-welcome"[\s\S]*?</dialog>', '', text)
    text = re.sub(r'<p class="fundraiser-footer-link"[^>]*>[\s\S]*?</p>', '', text)
    text = re.sub(r'<aside\b[^>]*class="fundraiser-announcement"[\s\S]*?</aside>', '', text)
    return re.sub(r'<url>\s*<loc>https://covenantschool\.com/fall-fundraiser</loc>[\s\S]*?</url>', '', text)

def prepare_html(text):
    text = prepare_progress(text)
    return text if SCRIPT in text else text.replace("</head>", SCRIPT + "</head>", 1)

# Thank-you bar: same rule and markup as assets/thank-you-banner.mjs (through Dec 31, 2026).
_thanks = (Path(__file__).parent / "assets/thank-you-banner.mjs").read_text()
THANKS_END = datetime.fromisoformat(re.search(r'THANKS_END_TIME = "([^"]+)"', _thanks)[1].replace("Z", "+00:00"))
THANKS_CSS = re.search(r"THANKS_CSS = '([^']+)'", _thanks)[1]
THANKS_BANNER = "".join(re.findall(r"'([^']*)'", _thanks.split("THANKS_BANNER =", 1)[1].split(";", 1)[0]))

def add_thanks(text, now=None):
    if (now or datetime.now(timezone.utc)) >= THANKS_END or 'class="ccs-thanks"' in text or "<body" not in text:
        return text
    text = text.replace("</head>", THANKS_CSS + "</head>", 1)
    return re.sub(r"(<body\b[^>]*>)", lambda m: m[1] + THANKS_BANNER, text, count=1)
