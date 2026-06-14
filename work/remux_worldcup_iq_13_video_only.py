import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / ".video_deps"))
sys.path.insert(0, r"C:\Users\Kentaro Kato\.cache\codex-runtimes\codex-primary-runtime\dependencies\python")
sys.path.insert(0, str(Path(__file__).resolve().parent))

import imageio_ffmpeg

import generate_worldcup_iq_thirteenth_videos as g


def main():
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    g.OUT_DIR.mkdir(parents=True, exist_ok=True)
    g.base.OUT_DIR = g.OUT_DIR
    timing = json.loads((g.OUT_DIR / "sync_timing.json").read_text(encoding="utf-8"))
    outputs = []
    for lang in ("ja", "zh", "en"):
        spec = dict(g.LANG[lang])
        durations = [scene["duration_seconds"] for scene in timing[lang]]
        old_video = g.OUT_DIR / f"worldcup_iq_{g.NUMBER}_{spec['suffix']}_openai_tts_synced.mp4"
        audio = g.OUT_DIR / f"_{lang}_existing_audio.m4a"
        subprocess.run(
            [ffmpeg, "-y", "-i", str(old_video), "-vn", "-c:a", "copy", str(audio)],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        video = g.make_video(lang, spec, durations)
        outputs.append(g.mux(spec, video, audio))
    for output in outputs:
        print(output)


if __name__ == "__main__":
    main()
