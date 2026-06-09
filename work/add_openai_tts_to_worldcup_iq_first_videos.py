import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / ".video_deps"))
sys.path.insert(0, r"C:\Users\Kentaro Kato\.cache\codex-runtimes\codex-primary-runtime\dependencies\python")

import imageio_ffmpeg


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "outputs" / "worldcup_iq_first_post"
KEY_FILE = ROOT / ".openai_key"

VOICE = "cedar"
MODEL = "gpt-4o-mini-tts"

BASE_INSTRUCTIONS = (
    "明るく熱量の高い日本人男性スポーツMC風で話してください。"
    "ワールドカップ直前番組の煽りナレーションのように、テンポよく、期待感を作ってください。"
    "声は力強く、聞き取りやすく、語尾に勢いを出してください。"
    "ただし叫びすぎず、早口になりすぎず、解説内容が自然に伝わるようにしてください。"
    "特定の人物の声まねや口癖の再現はしないでください。"
    "冒頭の一文は特に強く、視聴者を引き込むように読んでください。"
)

ITEMS = {
    "ja": {
        "input_video": "worldcup_iq_01_japanese.mp4",
        "output_video": "worldcup_iq_01_japanese_openai_tts.mp4",
        "audio": "_ja_openai_tts.mp3",
        "text": (
            "日本代表の初戦、ここを見ると一気に面白くなります！ "
            "ポイントは三つ。 "
            "一つ目、前線の守備。まえだ だいぜんが、どこから追い始めるか。 "
            "二つ目、中盤の立ち位置。えんどう わたる、たなか あお、さの かいしゅうが、どこで受けるか。 "
            "三つ目、右サイドの崩し。くぼ たけふさ、どうあん りつ、すがわら ゆきなりの関係です。 "
            "ワールドカップ初戦で、一番見たい選手は誰ですか！"
        ),
        "instructions": BASE_INSTRUCTIONS,
    },
    "en": {
        "input_video": "worldcup_iq_01_english.mp4",
        "output_video": "worldcup_iq_01_english_openai_tts.mp4",
        "audio": "_en_openai_tts.mp3",
        "text": (
            "Before Japan kicks off, these three points can change how you watch the game! "
            "First, the front press. Where does Daizen Maeda start the chase? "
            "Second, the midfield positions. Watch Endo, Tanaka, and Sano receive under pressure. "
            "Third, the right side. Kubo, Doan, and Sugawara can build the key triangle. "
            "Who are you watching in Japan's first match?"
        ),
        "instructions": (
            BASE_INSTRUCTIONS
            + "英語ナレーションとして、グローバルなサッカーファンに届く自然な英語発音で読んでください。"
        ),
    },
    "zh": {
        "input_video": "worldcup_iq_01_chinese.mp4",
        "output_video": "worldcup_iq_01_chinese_openai_tts.mp4",
        "audio": "_zh_openai_tts.mp3",
        "text": (
            "日本队首战之前，先看这三个关键点！ "
            "第一，前场压迫。前田大然会从哪里开始逼抢？ "
            "第二，中场站位。远藤航、田中碧、佐野海舟，会在哪里接球？ "
            "第三，右路进攻。久保建英、堂安律、菅原由势，能否形成关键三角？ "
            "日本队首战，你最想看谁的表现？"
        ),
        "instructions": (
            BASE_INSTRUCTIONS
            + "中国語ナレーションとして、簡体字中国語を自然で聞き取りやすい発音で読んでください。"
        ),
    },
}


def api_key():
    value = os.environ.get("OPENAI_API_KEY")
    if value:
        return value.strip()
    if KEY_FILE.exists():
        return KEY_FILE.read_text(encoding="utf-8").strip()
    raise SystemExit("OPENAI_API_KEY or .openai_key is required.")


def create_tts(key, item):
    audio_path = OUT_DIR / item["audio"]
    payload = {
        "model": MODEL,
        "voice": VOICE,
        "input": item["text"],
        "instructions": item["instructions"],
        "response_format": "mp3",
    }
    req = urllib.request.Request(
        "https://api.openai.com/v1/audio/speech",
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            audio_path.write_bytes(resp.read())
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        print(f"TTS request failed: HTTP {exc.code}", file=sys.stderr)
        print(body[:1000], file=sys.stderr)
        raise SystemExit(1)
    return audio_path


def media_duration(ffmpeg, path):
    result = subprocess.run(
        [ffmpeg, "-hide_banner", "-i", str(path)],
        text=True,
        capture_output=True,
    )
    match = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", result.stderr)
    if not match:
        raise RuntimeError(f"Could not read duration for {path}")
    hours, minutes, seconds = match.groups()
    return int(hours) * 3600 + int(minutes) * 60 + float(seconds)


def mux(item, audio_path):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    input_video = OUT_DIR / item["input_video"]
    output_video = OUT_DIR / item["output_video"]
    video_duration = media_duration(ffmpeg, input_video)
    audio_duration = media_duration(ffmpeg, audio_path)
    pad_duration = max(0.0, audio_duration - video_duration + 0.05)
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-i",
            str(input_video),
            "-i",
            str(audio_path),
            "-vf",
            f"tpad=stop_mode=clone:stop_duration={pad_duration:.3f}",
            "-t",
            f"{audio_duration:.3f}",
            "-map",
            "0:v",
            "-map",
            "1:a",
            "-c:v",
            "libx264",
            "-preset",
            "veryfast",
            "-crf",
            "18",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "160k",
            "-shortest",
            "-movflags",
            "+faststart",
            str(output_video),
        ],
        check=True,
    )
    audio_path.unlink(missing_ok=True)
    return output_video


def main():
    key = api_key()
    outputs = []
    for item in ITEMS.values():
        audio_path = create_tts(key, item)
        outputs.append(mux(item, audio_path))
    for path in outputs:
        print(path)


if __name__ == "__main__":
    main()
