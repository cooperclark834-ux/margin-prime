from pathlib import Path
import os
ROOT = Path(os.environ.get("MP_ROOT", Path(__file__).resolve().parent.parent))
DATA = ROOT / "data"
DB_PATH = DATA / "margin_prime.sqlite"
ORIGINALS = ROOT / "media" / "originals"   # read-only copies of ingested footage
PRODUCTIONS = ROOT / "productions"
REGISTRY = ROOT / "registry"
BRAIN = ROOT / "brain"
FONT_CAPTION = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
FONT_UI = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
FONT_TITLE = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
W, H, FPS = 1080, 1920, 30
