from __future__ import annotations

import json
import subprocess
import urllib.request
from pathlib import Path

BASE_URL = "http://192.168.3.81:8880"
ROOT = Path(__file__).parent
AUDIO = ROOT / "audio"


def duration(path: Path) -> float:
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        check=True, capture_output=True, text=True,
    )
    return float(result.stdout.strip())


def stamp(seconds: float) -> str:
    milliseconds = round(seconds * 1000)
    hours, rem = divmod(milliseconds, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, millis = divmod(rem, 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{millis:03}"


def main() -> None:
    scenes = json.loads((ROOT / "narration.json").read_text())
    AUDIO.mkdir(exist_ok=True)
    srt = []
    cursor = 0.0
    for i, scene in enumerate(scenes, start=1):
        payload = json.dumps({
            "model": "kokoro",
            "voice": "b_jarvis",
            "input": scene["text"],
            "response_format": "wav",
            "stream": False,
            "speed": 1.0,
        }).encode()
        request = urllib.request.Request(
            f"{BASE_URL}/v1/audio/speech", data=payload,
            headers={"Content-Type": "application/json"}, method="POST",
        )
        with urllib.request.urlopen(request, timeout=180) as response:
            wav = response.read()
        path = AUDIO / f"scene{i}.wav"
        path.write_bytes(wav)
        length = duration(path)
        srt.extend([
            str(i),
            f"{stamp(cursor)} --> {stamp(cursor + length)}",
            scene["text"],
            "",
        ])
        print(f"scene{i}: {length:.2f}s, {len(wav)} bytes")
        cursor += length
    (ROOT / "recursion.srt").write_text("\n".join(srt), encoding="utf-8")
    print(f"Total narration: {cursor:.2f}s")


if __name__ == "__main__":
    main()
