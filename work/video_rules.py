MAX_VIDEO_SECONDS = 59.5

# Keep non-ASCII validation tokens escaped so this source file remains safe
# even when tools display it through a non-UTF-8 console.
REQUIRED_UPLOAD_HASHTAGS = (
    "#TikTokSoccer\u30ad\u30e3\u30f3\u30da\u30fc\u30f3",
    "#tiktoksoccercampaign",
    "#soccertiktok",
)

MOJIBAKE_MARKERS = (
    "\ufffd",
    "\u7e67",
    "\u7e3a",
    "\u86fb",
    "\u8373",
    "\u870a",
    "\u873f",
    "\u8b41",
    "\u8b5a",
    "\u8b5f",
    "\u8b5b",
    "\u9025",
    "\u970d",
    "\u8b0c",
    "\u968a",
    "\u9ade",
    "\u9076",
    "\u96aa",
    "\u96b8",
    "\u87df",
    "\u87c6",
    "\u8737",
    "\u8763",
    "\u8398",
)

CHINESE_TEXT_MARKERS = (
    "\u30fb",
    "\u00b7",
)

JAPANESE_TTS_PRONUNCIATIONS = {
    "\u4e0a\u7530\u7dba\u4e16": "\u3046\u3048\u3060 \u3042\u3084\u305b",
    "\u939c\u7530\u5927\u5730": "\u304b\u307e\u3060 \u3060\u3044\u3061",
    "\u4e2d\u6751\u656c\u6597": "\u306a\u304b\u3080\u3089 \u3051\u3044\u3068",
    "\u4f0a\u6771\u7d14\u4e5f": "\u3044\u3068\u3046 \u3058\u3085\u3093\u3084",
    "\u9234\u6728\u5f69\u8276": "\u3059\u305a\u304d \u3056\u3044\u304a\u3093",
    "\u4f50\u91ce\u6d77\u821f": "\u3055\u306e \u304b\u3044\u3057\u3085\u3046",
    "\u5c0f\u5ddd\u822a\u57fa": "\u304a\u304c\u308f \u3053\u3046\u304d",
    "\u5802\u5b89\u5f8b": "\u3069\u3046\u3042\u3093 \u308a\u3064",
    "\u4e45\u4fdd\u5efa\u82f1": "\u304f\u307c \u305f\u3051\u3075\u3055",
    "\u524d\u7530\u5927\u7136": "\u307e\u3048\u3060 \u3060\u3044\u305c\u3093",
    "\u4e0a\u7530": "\u3046\u3048\u3060",
    "\u939c\u7530": "\u304b\u307e\u3060",
    "\u4e2d\u6751": "\u306a\u304b\u3080\u3089",
    "\u4f0a\u6771": "\u3044\u3068\u3046",
    "\u9234\u6728": "\u3059\u305a\u304d",
    "\u5c0f\u5ddd": "\u304a\u304c\u308f",
    "\u5802\u5b89": "\u3069\u3046\u3042\u3093",
    "\u4e45\u4fdd": "\u304f\u307c",
    "\u524d\u7530": "\u307e\u3048\u3060",
}

JAPANESE_LANGUAGE_KEYS = {"ja", "jp", "japanese"}

FIXTURE_ALIASES = {
    "IR IRAN": "IRAN",
    "IRN": "IRAN",
    "CABO VERDE": "CAPE VERDE",
    "CPV": "CAPE VERDE",
    "KSA": "SAUDI ARABIA",
}

ROUND_OF_32_FORBIDDEN_NEXT_STAGE_TERMS = (
    "ベスト8",
    "ベストエイト",
    "8強",
    "八強",
    "R8",
    "quarter final",
    "quarter-final",
    "quarter finals",
    "quarter-finals",
    "last eight",
)


def validate_video_duration(duration_seconds, label="video"):
    if duration_seconds > MAX_VIDEO_SECONDS:
        raise RuntimeError(
            f"{label} is {duration_seconds:.2f}s. "
            f"Videos must be {MAX_VIDEO_SECONDS:.1f}s or shorter."
        )


def _snippet(text, index, radius=18):
    start = max(0, index - radius)
    end = min(len(text), index + radius)
    return text[start:end].replace("\n", "\\n")


def validate_text_integrity(text, label="text", language=None):
    for marker in MOJIBAKE_MARKERS:
        index = text.find(marker)
        if index != -1:
            raise RuntimeError(
                f"{label} contains possible mojibake marker {marker!r}: "
                f"{_snippet(text, index)}"
            )
    if language == "chinese":
        for marker in CHINESE_TEXT_MARKERS:
            index = text.find(marker)
            if index != -1:
                raise RuntimeError(
                    f"{label} contains a Japanese-style separator in Chinese text {marker!r}: "
                    f"{_snippet(text, index)}"
                )


def validate_required_upload_hashtags(text, label="upload text"):
    missing = [tag for tag in REQUIRED_UPLOAD_HASHTAGS if tag not in text]
    if missing:
        raise RuntimeError(f"{label} is missing required hashtags: {', '.join(missing)}")


def is_japanese_language_key(language):
    return str(language).lower() in JAPANESE_LANGUAGE_KEYS


def apply_japanese_tts_pronunciations(text):
    fixed = text
    for name, reading in sorted(
        JAPANESE_TTS_PRONUNCIATIONS.items(), key=lambda item: len(item[0]), reverse=True
    ):
        fixed = fixed.replace(name, reading)
    return fixed


def prepare_tts_segments_for_language(language, segments):
    if not is_japanese_language_key(language):
        return list(segments)
    return [apply_japanese_tts_pronunciations(segment) for segment in segments]


def validate_japanese_tts_pronunciations(segments, label="Japanese TTS"):
    text = "\n".join(segments)
    for name in JAPANESE_TTS_PRONUNCIATIONS:
        index = text.find(name)
        if index != -1:
            raise RuntimeError(
                f"{label} contains an unchecked kanji player name {name!r}: "
                f"{_snippet(text, index)}"
            )


def normalize_fixture_name(value):
    normalized = " ".join(str(value).upper().replace(" VS ", " V ").split())
    for source, target in FIXTURE_ALIASES.items():
        normalized = normalized.replace(source, target)
    return normalized


def validate_expected_fixture_scope(actual_fixtures, expected_fixtures, label="matchday fixtures"):
    actual = {normalize_fixture_name(item) for item in actual_fixtures}
    expected = {normalize_fixture_name(item) for item in expected_fixtures}
    missing = sorted(expected - actual)
    extra = sorted(actual - expected)
    if missing or extra:
        details = []
        if missing:
            details.append(f"missing expected fixtures: {', '.join(missing)}")
        if extra:
            details.append(f"unexpected fixtures: {', '.join(extra)}")
        raise RuntimeError(f"{label} fixture scope mismatch; " + "; ".join(details))


def validate_round_of_32_winner_advances_to_round_of_16(texts, label="knockout stage text"):
    combined = "\n".join(str(text) for text in texts)
    lower = combined.lower()
    for term in ROUND_OF_32_FORBIDDEN_NEXT_STAGE_TERMS:
        haystack = lower if term.isascii() else combined
        needle = term.lower() if term.isascii() else term
        index = haystack.find(needle)
        if index != -1:
            raise RuntimeError(
                f"{label} contains an incorrect Round of 32 next-stage term {term!r}. "
                "A Round of 32 winner advances to the Round of 16, not the quarter-finals."
            )


def validate_match_scorer_terms(texts, required_terms=(), forbidden_terms=(), label="match scorer text"):
    combined = "\n".join(str(text) for text in texts)
    lower = combined.lower()
    missing = []
    for term in required_terms:
        haystack = lower if str(term).isascii() else combined
        needle = str(term).lower() if str(term).isascii() else str(term)
        if needle not in haystack:
            missing.append(str(term))
    if missing:
        raise RuntimeError(f"{label} is missing required scorer terms: {', '.join(missing)}")

    for term in forbidden_terms:
        haystack = lower if str(term).isascii() else combined
        needle = str(term).lower() if str(term).isascii() else str(term)
        index = haystack.find(needle)
        if index != -1:
            raise RuntimeError(
                f"{label} contains forbidden scorer term {term!r}: "
                f"{_snippet(combined, index)}"
            )


def validate_match_goal_timeline(actual_goals, expected_goals, label="match goal timeline"):
    actual = [(str(minute), str(scorer).upper()) for minute, scorer in actual_goals]
    expected = [(str(minute), str(scorer).upper()) for minute, scorer in expected_goals]
    if actual != expected:
        raise RuntimeError(
            f"{label} goal timeline mismatch; expected {expected!r}, got {actual!r}"
        )
