import json
from pathlib import Path

from video_rules import validate_required_upload_hashtags, validate_text_integrity


MUSIC_TITLE = "DAI DAI FIFA WORLD CUP 2026"
MUSIC_SOURCE = "favorites"
MUSIC_VOLUME_DB = -15
TIMEZONE = "Asia/Tokyo"
DEFAULT_SCHEDULE_TIME = "19:30"

LANGUAGE_ORDER = ("japanese", "chinese", "english")
LANGUAGE_LABELS = {
    "japanese": "Japanese",
    "chinese": "Chinese",
    "english": "English",
}

LANGUAGE_RULE_KEYS = {
    "japanese": "japanese",
    "chinese": "chinese",
    "english": "english",
}


def _relative_name(path):
    return path.name if isinstance(path, Path) else str(path)


def _timing_duration(timing, language):
    lang_key = {"japanese": "ja", "chinese": "zh", "english": "en"}[language]
    scenes = timing.get(lang_key) or []
    if not scenes:
        return None
    return round(max(float(scene.get("end_seconds", 0.0)) for scene in scenes), 2)


def _find_single(directory, pattern):
    matches = sorted(directory.glob(pattern))
    return matches[-1] if matches else None


def validate_caption_file(path, language):
    text = Path(path).read_text(encoding="utf-8")
    label = f"{Path(path).name} ({language})"
    validate_text_integrity(text, label=label, language=LANGUAGE_RULE_KEYS.get(language))
    validate_required_upload_hashtags(text, label=label)


def discover_posts(output_dir, timing=None):
    output_dir = Path(output_dir)
    timing = timing or {}
    posts = []
    for language in LANGUAGE_ORDER:
        video = _find_single(output_dir, f"*_{language}_openai_tts*_synced.mp4")
        if video is None:
            video = _find_single(output_dir, f"*_{language}_openai_tts*.mp4")
        if video is None:
            video = _find_single(output_dir, f"*_{language}.mp4")

        caption = _find_single(output_dir, f"*_{language}_upload_text.txt")
        thumbnail = _find_single(output_dir, f"*_{language}_thumbnail.jpg")
        if video is None and caption is None:
            continue
        if caption is not None:
            validate_caption_file(caption, language)

        posts.append(
            {
                "id": language,
                "language": LANGUAGE_LABELS[language],
                "video": _relative_name(video) if video else None,
                "caption": _relative_name(caption) if caption else None,
                "thumbnail": _relative_name(thumbnail) if thumbnail else None,
                "duration_seconds": _timing_duration(timing, language),
                "scheduled_for": None,
                "status": {
                    "generated": bool(video and video.exists() and caption and caption.exists()),
                    "uploaded": False,
                    "music_set": False,
                    "volume_set": False,
                    "scheduled": False,
                    "verified": False,
                },
                "notes": "",
            }
        )
    return posts


def build_status(output_dir, posts, default_schedule_time=DEFAULT_SCHEDULE_TIME):
    return {
        "schema_version": 1,
        "platform": "TikTok Studio",
        "timezone": TIMEZONE,
        "default_schedule_time": default_schedule_time,
        "music": {
            "source": MUSIC_SOURCE,
            "title": MUSIC_TITLE,
            "volume_db": MUSIC_VOLUME_DB,
        },
        "browser_preflight": [
            "Close duplicate TikTok Studio tabs before starting.",
            "Use one fresh TikTok Studio upload tab per video.",
            "Confirm the editor Save button is visible before adding music.",
            "After every scheduled post, verify it appears in TikTok Studio Content.",
        ],
        "posts": posts,
        "overall_status": "awaiting_tiktok_studio_upload",
        "output_dir": Path(output_dir).name,
    }


def render_upload_plan(status):
    lines = [
        "TikTok Upload Plan",
        "",
        f"Platform: {status['platform']}",
        f"Timezone: {status['timezone']}",
        f"Default schedule time: {status['default_schedule_time']}",
        f"Music: {status['music']['title']}",
        f"Music source: {status['music']['source']}",
        f"Audio volume: {status['music']['volume_db']} dB",
        "",
        "Preflight",
    ]
    lines.extend(f"- {item}" for item in status["browser_preflight"])
    lines.extend(["", "Posts"])
    for post in status["posts"]:
        lines.extend(
            [
                f"- {post['language']}",
                f"  Video: {post.get('video') or 'missing'}",
                f"  Caption: {post.get('caption') or 'missing'}",
                f"  Thumbnail: {post.get('thumbnail') or 'missing'}",
                f"  Duration seconds: {post.get('duration_seconds') or 'unknown'}",
                f"  Schedule: {post.get('scheduled_for') or status['default_schedule_time']}",
                f"  Checklist: upload video, paste caption, add music, set {status['music']['volume_db']} dB, schedule, verify in Content.",
            ]
        )
    lines.extend(
        [
            "",
            "Recovery",
            "- If upload fails, close duplicate TikTok Studio tabs and restart from this post.",
            "- If music Save is not visible, widen the Chrome window before continuing.",
            "- Update scheduled_status.json after each completed step.",
            "",
        ]
    )
    return "\n".join(lines)


def write_upload_workflow_files(output_dir, posts=None, timing=None, default_schedule_time=DEFAULT_SCHEDULE_TIME):
    output_dir = Path(output_dir)
    posts = posts or discover_posts(output_dir, timing=timing)
    status = build_status(output_dir, posts, default_schedule_time=default_schedule_time)
    (output_dir / "scheduled_status.json").write_text(
        json.dumps(status, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (output_dir / "upload_plan.txt").write_text(render_upload_plan(status), encoding="utf-8")
    (output_dir / "publishing_plan.json").write_text(
        json.dumps(
            {
                "platform": status["platform"],
                "timezone": status["timezone"],
                "scheduled_at": None,
                "music": status["music"],
                "posts": status["posts"],
                "status": status["overall_status"],
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return status
