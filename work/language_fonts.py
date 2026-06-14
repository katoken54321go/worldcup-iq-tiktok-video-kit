from pathlib import Path


FONT_CANDIDATES = {
    "ja": [
        Path(r"C:\Windows\Fonts\meiryob.ttc"),
        Path(r"C:\Windows\Fonts\YuGothB.ttc"),
        Path(r"C:\Windows\Fonts\meiryo.ttc"),
        Path(r"C:\Windows\Fonts\YuGothM.ttc"),
        Path(r"C:\Windows\Fonts\msgothic.ttc"),
    ],
    "zh": [
        Path(r"C:\Windows\Fonts\msyhbd.ttc"),
        Path(r"C:\Windows\Fonts\msyh.ttc"),
        Path(r"C:\Windows\Fonts\simsun.ttc"),
    ],
    "en": [
        Path(r"C:\Windows\Fonts\arialbd.ttf"),
        Path(r"C:\Windows\Fonts\arial.ttf"),
    ],
}


def resolve_font_path(lang):
    if lang not in FONT_CANDIDATES:
        raise ValueError(f"Unsupported language for font selection: {lang}")
    for path in FONT_CANDIDATES[lang]:
        if path.exists():
            validate_font_path(lang, path)
            return path
    raise FileNotFoundError(f"No usable {lang} font found")


def validate_font_path(lang, path):
    name = Path(path).name.lower()
    if lang == "ja" and ("msyh" in name or "simsun" in name):
        raise RuntimeError(f"Chinese font cannot be used for Japanese video: {path}")
    if lang == "zh" and ("meiryo" in name or "yugoth" in name or "msgothic" in name):
        raise RuntimeError(f"Japanese font cannot be used for Chinese video: {path}")
