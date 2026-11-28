#!/usr/bin/env python3
"""Read media metadata without editing it. Requires ffprobe or Pillow for images."""
import argparse
import json
import shutil
import subprocess
from pathlib import Path

def inspect(path):
    p = Path(path).resolve()
    if not p.is_file():
        raise ValueError("File does not exist")
    result = {"file": p.name, "bytes": p.stat().st_size, "perceptual_review": False}
    if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".tif", ".tiff"}:
        try:
            from PIL import Image, ImageOps
        except ImportError as exc:
            raise RuntimeError("Pillow is required for image metadata") from exc
        with Image.open(p) as im:
            orientation = im.getexif().get(274)
            oriented = ImageOps.exif_transpose(im)
            result.update(kind="image", format=im.format, width=oriented.width,
                          height=oriented.height, mode=im.mode, exif_orientation=orientation)
    else:
        probe = shutil.which("ffprobe")
        if not probe:
            raise RuntimeError("ffprobe is required for audio/video metadata")
        cmd = [probe, "-v", "error", "-show_format", "-show_streams",
               "-of", "json", str(p)]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if proc.returncode:
            raise ValueError("ffprobe could not read this media file")
        data = json.loads(proc.stdout)
        result.update(kind="media", duration=data.get("format", {}).get("duration"),
                      streams=[{k: s[k] for k in (
                          "index", "codec_type", "codec_name", "width", "height",
                          "pix_fmt", "r_frame_rate", "avg_frame_rate", "sample_rate",
                          "channels", "side_data_list") if k in s}
                          for s in data.get("streams", [])])
    result["limitations"] = ["Metadata only; does not certify playback, audio quality, product fidelity or publication readiness."]
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", help="Local files to inspect")
    args = parser.parse_args()
    failed = False
    reports = []
    for name in args.files:
        try:
            reports.append(inspect(name))
        except (ValueError, RuntimeError, OSError, subprocess.TimeoutExpired) as exc:
            failed = True
            reports.append({"file": Path(name).name, "error": str(exc)})
    print(json.dumps(reports, ensure_ascii=False, indent=2))
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())

