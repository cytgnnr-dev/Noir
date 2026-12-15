"""Settings, read from environment variables (or a .env file next to app.py)."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_dotenv() -> None:
    env = ROOT / ".env"
    if not env.exists():
        return
    for line in env.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


_load_dotenv()

DATA = Path(os.environ.get("TOP5_DATA", ROOT / "data"))
DOWNLOADS = DATA / "downloads"
UPLOADS = DATA / "uploads"
JOBS = DATA / "jobs"
OUTPUT = DATA / "output"
CACHE = DATA / "cache"
for _d in (DOWNLOADS, UPLOADS, JOBS, OUTPUT, CACHE):
    _d.mkdir(parents=True, exist_ok=True)

ASSETS = ROOT / "assets"
FONTS_DIR = ASSETS / "fonts"
MUSIC_DIR = ASSETS / "music"          # put your own licensed music here (mp3/wav/m4a/ogg)
MUSIC_DIR.mkdir(parents=True, exist_ok=True)

YOUTUBE_API_KEY = os.environ.get("YOUTUBE_API_KEY", "")
REDDIT_CLIENT_ID = os.environ.get("REDDIT_CLIENT_ID", "")
REDDIT_CLIENT_SECRET = os.environ.get("REDDIT_CLIENT_SECRET", "")
ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY", "")
ELEVENLABS_VOICE_ID = os.environ.get("ELEVENLABS_VOICE_ID", "")
CLAUDE_MODEL = os.environ.get("TOP5_CLAUDE_MODEL", "claude-opus-5-5")
WHISPER_MODEL = os.environ.get("TOP5_WHISPER_MODEL", "base.en")

# Wikimedia (and good API etiquette) require contact info in the User-Agent: set TOP5_CONTACT
# to your e-mail address or website in .env, otherwise Commons downloads get HTTP 429.
TOP5_CONTACT = os.environ.get("TOP5_CONTACT", "")
USER_AGENT = f"Top5Studio/1.0 ({TOP5_CONTACT or 'contact not configured'}) python-requests"
HTTP_TIMEOUT = 25


def anthropic_available() -> bool:
    """True if the Anthropic SDK can find credentials (API key, token or `ant auth login` profile)."""
    if os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("ANTHROPIC_AUTH_TOKEN"):
        return True
    return (Path.home() / ".config" / "anthropic").exists()
