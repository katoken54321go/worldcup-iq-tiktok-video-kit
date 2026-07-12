import json
from pathlib import Path

from PIL import Image, ImageDraw

import generate_worldcup_iq_fifth_videos as base


VARIANTS = ("primary", "score", "question")
DEFAULT_QUESTIONS = {
    "ja": "なぜ起きた？",
    "zh": "为什么会这样？",
    "en": "WHY DID IT HAPPEN?",
}


def _lang_suffix(lang, spec):
    return spec.get("suffix") or {"ja": "japanese", "zh": "chinese", "en": "english"}[lang]


def _resolve_value(match, spec, key, lang):
    value = spec.get(key)
    if value is None:
        value = match.get(key)
    if isinstance(value, dict):
        suffix = _lang_suffix(lang, spec)
        return value.get(lang) or value.get(suffix) or value.get("default")
    return value


def _resolve_asset_path(root_dir, match, spec, lang):
    value = _resolve_value(match, spec, "hero_asset", lang) or _resolve_value(match, spec, "thumbnail_asset", lang)
    if not value:
        return None

    raw = Path(str(value))
    candidates = [raw] if raw.is_absolute() else [
        Path(root_dir) / raw,
        Path(root_dir) / "work" / raw,
        Path(__file__).resolve().parent / raw,
    ]
    for path in candidates:
        if path.exists():
            return path
    return None


def _cover_crop(path, size, focus_x=0.5, focus_y=0.38):
    image = Image.open(path).convert("RGB")
    iw, ih = image.size
    tw, th = size
    scale = max(tw / iw, th / ih)
    image = image.resize((int(iw * scale), int(ih * scale)), Image.Resampling.LANCZOS)
    left = int((image.width - tw) * focus_x)
    top = int((image.height - th) * focus_y)
    left = max(0, min(image.width - tw, left))
    top = max(0, min(image.height - th, top))
    return image.crop((left, top, left + tw, top + th))


def _darken_for_text(image):
    overlay = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    width, height = image.size
    for y in range(height):
        top_alpha = int(max(0, 1 - y / 420) * 140)
        bottom_alpha = int(max(0, (y - 520) / 520) * 205)
        alpha = max(top_alpha, bottom_alpha)
        draw.line((0, y, width, y), fill=(0, 0, 0, min(215, alpha)))
    for x in range(width):
        side = min(x, width - x) / (width / 2)
        alpha = int(max(0, 1 - side) * 110)
        if alpha:
            draw.line((x, 0, x, height), fill=(0, 0, 0, alpha))
    return Image.alpha_composite(image.convert("RGBA"), overlay).convert("RGB")


def _fallback_background(match):
    image = Image.new("RGB", (base.W, base.H), (4, 14, 18))
    draw = ImageDraw.Draw(image)
    accent = match.get("accent", (255, 218, 72))
    for y in range(base.H):
        t = y / base.H
        draw.line(
            (0, y, base.W, y),
            fill=(int(5 + 9 * t), int(18 + 37 * t), int(23 + 24 * t)),
        )
    for r in range(460, 80, -24):
        alpha = r / 460
        color = (
            int(accent[0] * alpha * 0.18),
            int(accent[1] * alpha * 0.18),
            int(accent[2] * alpha * 0.18),
        )
        draw.ellipse((360 - r, 265 - r, 360 + r, 265 + r), outline=color, width=5)
    return image


def _draw_celebration_silhouette(draw, match):
    accent = match.get("accent", (255, 218, 72))
    dark = (8, 26, 31)
    edge = tuple(max(0, int(c * 0.92)) for c in accent)
    draw.line((300, 500, 118, 280), fill=edge, width=24)
    draw.line((420, 500, 604, 270), fill=edge, width=24)
    draw.line((300, 500, 118, 280), fill=(18, 42, 48), width=15)
    draw.line((420, 500, 604, 270), fill=(18, 42, 48), width=15)
    draw.ellipse((240, 206, 480, 446), fill=dark, outline=edge, width=7)
    draw.rounded_rectangle((190, 428, 530, 850), radius=140, fill=dark, outline=edge, width=7)
    draw.rectangle((0, 850, base.W, base.H), fill=(0, 0, 0))
    draw.line((0, 850, base.W, 850), fill=edge, width=6)


def _tokens(text):
    return text.split(" ") if " " in text else list(text)


def _join_tokens(tokens, compact):
    return "".join(tokens) if compact else " ".join(tokens)


def _wrap_text(draw, text, font, max_width, max_lines, stroke=4):
    text = str(text).strip()
    if not text:
        return ""
    lines = []
    for hard_line in text.splitlines():
        compact = " " not in hard_line
        current = []
        for token in _tokens(hard_line):
            candidate = current + [token]
            candidate_text = _join_tokens(candidate, compact)
            width, _ = base.text_size(draw, candidate_text, font, stroke=stroke)
            if width <= max_width or not current:
                current = candidate
            else:
                lines.append(_join_tokens(current, compact))
                current = [token]
                if len(lines) >= max_lines:
                    return "\n".join(lines[:max_lines])
        if current:
            lines.append(_join_tokens(current, compact))
        if len(lines) >= max_lines:
            return "\n".join(lines[:max_lines])
    return "\n".join(lines[:max_lines])


def _draw_center_block(draw, text, y, max_width, max_height, start_size, min_size, fill, stroke=5, max_lines=2, spacing=8):
    for size in range(start_size, min_size - 1, -2):
        font = base.font(size)
        wrapped = _wrap_text(draw, text, font, max_width, max_lines=max_lines, stroke=stroke)
        width, height = base.text_size(draw, wrapped, font, stroke=stroke, spacing=spacing)
        if width <= max_width and height <= max_height:
            base.draw_center(draw, wrapped, y, font, fill=fill, stroke=stroke, spacing=spacing)
            return wrapped
    font = base.font(min_size)
    wrapped = _wrap_text(draw, text, font, max_width, max_lines=max_lines, stroke=stroke)
    base.draw_center(draw, wrapped, y, font, fill=fill, stroke=stroke, spacing=spacing)
    return wrapped


def _draw_header(draw, match, spec):
    draw.rectangle((0, 0, base.W, 74), fill=(0, 0, 0))
    draw.text((24, 20), spec.get("footer", "World Cup IQ Lab"), font=base.FONT_SMALL, fill="white")
    day = match.get("day") or match.get("day_label") or "MATCH DAY"
    day_font = base.fitted_font(draw, day, 160, 25, min_size=17, stroke=1)
    tw, _ = base.text_size(draw, day, day_font, stroke=1)
    draw.text((base.W - tw - 24, 20), day, font=day_font, fill=match.get("accent", (255, 218, 72)), stroke_width=1, stroke_fill="black")


def _draw_score_ribbon(draw, match, spec, y):
    score = spec.get("cover_score") or match.get("score", "")
    if not score:
        return
    accent = match.get("accent", (255, 218, 72))
    base.draw_panel(draw, (36, y, base.W - 36, y + 70), fill=(0, 0, 0), outline=accent, width=4, radius=14)
    font = base.fitted_font(draw, score, base.W - 96, 34, min_size=21, stroke=3)
    base.draw_center(draw, score, y + 16, font, fill="white", stroke=3)


def _cover_text(match, spec, lang, variant):
    if variant == "score":
        return spec.get("cover_score_text") or match.get("score") or spec.get("hook") or spec.get("thumb")
    if variant == "question":
        return spec.get("cover_question") or match.get("cover_question") or DEFAULT_QUESTIONS.get(lang, "WHY?")
    return spec.get("cover_text") or spec.get("thumb") or spec.get("hook") or match.get("score", "")


def _cover_kicker(match, spec, lang, variant):
    if variant == "score":
        return spec.get("cover_score_kicker") or spec.get("hook") or "RESULT"
    if variant == "question":
        return spec.get("cover_question_kicker") or spec.get("thumb") or spec.get("hook") or "TACTICAL POINT"
    return spec.get("cover_kicker") or match.get("hero_name") or spec.get("hook") or "BIG MOMENT"


def make_growth_thumbnail(match, spec, lang, root_dir, variant="primary"):
    base.set_language_fonts(lang)
    asset = _resolve_asset_path(root_dir, match, spec, lang)
    focus_x = float(_resolve_value(match, spec, "hero_focus_x", lang) or 0.5)
    focus_y = float(_resolve_value(match, spec, "hero_focus_y", lang) or 0.38)
    if asset:
        image = _cover_crop(asset, (base.W, base.H), focus_x=focus_x, focus_y=focus_y)
        image = _darken_for_text(image)
    else:
        image = _fallback_background(match)
        draw = ImageDraw.Draw(image)
        _draw_celebration_silhouette(draw, match)

    draw = ImageDraw.Draw(image)
    accent = match.get("accent", (255, 218, 72))
    _draw_header(draw, match, spec)
    _draw_center_block(draw, _cover_kicker(match, spec, lang, variant), 108, base.W - 54, 64, 34, 18, fill=accent, stroke=3, max_lines=1)

    if variant == "score":
        _draw_score_ribbon(draw, match, spec, 300)
        main_y, main_h = 585, 190
    else:
        _draw_score_ribbon(draw, match, spec, 206)
        main_y, main_h = 880, 170

    base.draw_panel(draw, (38, main_y - 26, base.W - 38, main_y + main_h), fill=(0, 0, 0), outline=accent, width=5, radius=20)
    _draw_center_block(draw, _cover_text(match, spec, lang, variant), main_y + 18, base.W - 92, main_h - 36, 62, 27, fill="white", stroke=5, max_lines=2, spacing=10)

    if variant != "score":
        name = _resolve_value(match, spec, "hero_name", lang) or match.get("hero_name")
        if name:
            name = str(name).upper()
            name_font = base.fitted_font(draw, name, base.W - 90, 34, min_size=22, stroke=3)
            tw, _ = base.text_size(draw, name, name_font, stroke=3)
            draw.text(((base.W - tw) / 2, 804), name, font=name_font, fill=accent, stroke_width=3, stroke_fill="black")

    draw.text(
        (18, base.H - 28),
        "Cover system: hero-first / tactics after hook",
        font=base.FONT_TINY,
        fill=(235, 235, 235),
        stroke_width=1,
        stroke_fill="black",
    )
    return image


def save_growth_thumbnails(match, spec, lang, out_dir, root_dir):
    out_dir = Path(out_dir)
    suffix = _lang_suffix(lang, spec)
    number = match["number"]
    paths = {}
    for variant in VARIANTS:
        image = make_growth_thumbnail(match, spec, lang, root_dir, variant=variant)
        filename = f"worldcup_iq_{number}_{suffix}_thumbnail.jpg" if variant == "primary" else f"worldcup_iq_{number}_{suffix}_thumbnail_{variant}.jpg"
        path = out_dir / filename
        image.save(path, quality=95)
        paths[variant] = filename

    manifest_path = out_dir / "thumbnail_candidates.json"
    if manifest_path.exists():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            manifest = {}
    else:
        manifest = {}
    manifest[suffix] = {
        "rule": "hero-first thumbnail: player/reaction image first, tactics after the hook",
        "primary": paths["primary"],
        "candidates": paths,
        "hero_asset": str(_resolve_asset_path(root_dir, match, spec, lang) or ""),
        "hero_name": _resolve_value(match, spec, "hero_name", lang) or match.get("hero_name", ""),
    }
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return out_dir / paths["primary"]
