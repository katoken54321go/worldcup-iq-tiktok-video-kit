MAX_VIDEO_SECONDS = 59.5


def validate_video_duration(duration_seconds, label="video"):
    if duration_seconds > MAX_VIDEO_SECONDS:
        raise RuntimeError(
            f"{label} is {duration_seconds:.2f}s. "
            f"Videos must be {MAX_VIDEO_SECONDS:.1f}s or shorter."
        )
