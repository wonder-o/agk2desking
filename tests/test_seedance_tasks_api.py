import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import agk2video


class SeedanceTaskAPITests(unittest.TestCase):
    def test_create_payload_uses_v3_content_schema(self):
        parser = agk2video.build_parser()
        args = parser.parse_args([
            "create", "--model", "doubao-seedance-2-5", "--prompt", "A scene",
            "--first-frame", "https://example.test/first.png",
            "--video-url", "https://example.test/ref.mp4", "--audio-url", "https://example.test/ref.wav",
            "--duration", "8", "--resolution", "1080p", "--ratio", "adaptive", "--dry-run",
        ])
        with patch.object(agk2video, "BASE_URL", "https://llm.aigokey.com"):
            payload = agk2video.build_create_payload(args)
            self.assertEqual(agk2video.create_path(payload), agk2video.SEEDANCE_TASKS_PATH)
            body = agk2video.seedance_payload(payload)
            self.assertEqual(body["content"], [
                {"type": "text", "text": "A scene"},
                {"type": "image_url", "image_url": {"url": "https://example.test/first.png"},
                 "role": "first_frame"},
                {"type": "video_url", "video_url": {"url": "https://example.test/ref.mp4"},
                 "role": "reference_video"},
                {"type": "audio_url", "audio_url": {"url": "https://example.test/ref.wav"},
                 "role": "reference_audio"},
            ])
            self.assertEqual(body["duration"], 8)
            self.assertEqual(body["resolution"], "1080p")
            self.assertNotIn("prompt", body)
            self.assertEqual(agk2video.task_path("cgt-20261228-example"),
                             "/api/v3/contents/generations/tasks/cgt-20261228-example")

    def test_wait_and_download_accepts_succeeded_content_url(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "video.mp4"
            args = agk2video.build_parser().parse_args(["get", "cgt-example", "--download", str(output)])
            response = {"id": "cgt-example", "status": "succeeded",
                        "content": {"video_url": "https://example.test/video.mp4"}}
            with patch.object(agk2video, "request", return_value=response) as request, \
                    patch.object(agk2video, "request_bytes", return_value=b"video") as download:
                result = agk2video.cmd_get(args)
            request.assert_called_once_with("GET", "/api/v3/contents/generations/tasks/cgt-example", timeout=60.0)
            download.assert_called_once_with("https://example.test/video.mp4", timeout=60.0)
            self.assertEqual(output.read_bytes(), b"video")
            self.assertEqual(result["downloaded_video"], str(output))

    def test_other_models_keep_legacy_endpoint(self):
        self.assertEqual(agk2video.create_path({"model": "muse-video"}), agk2video.VIDEO_PATH)
        self.assertEqual(agk2video.task_path("vid-legacy"), "/v1/videos/vid-legacy")


if __name__ == "__main__":
    unittest.main()
