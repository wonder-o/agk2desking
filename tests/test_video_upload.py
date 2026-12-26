import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import agk2video


class VideoUploadTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="agk2video-upload-")
        self.addCleanup(self.tmp.cleanup)
        self.directory = Path(self.tmp.name)

    def test_image_uses_dedicated_route_and_file_only(self):
        image = self.directory / "reference.png"
        image.write_bytes(b"png-data")
        response = unittest.mock.Mock()
        response.__enter__ = lambda _self: _self
        response.__exit__ = lambda *_args: None
        response.read.return_value = json.dumps({"url": "https://example.com/reference.png"}).encode()

        with patch.object(agk2video, "api_key", return_value="test-key"), \
                patch.object(agk2video, "urlopen", return_value=response) as urlopen:
            result = agk2video.multipart_request("image", str(image))

        request = urlopen.call_args.args[0]
        self.assertEqual(request.full_url, "https://llm.aigokey.com/v1/uploads/images")
        self.assertIn(b'name="file"; filename="reference.png"', request.data)
        self.assertNotIn(b'name="kind"', request.data)
        self.assertEqual(result["url"], "https://example.com/reference.png")

    def test_audio_keeps_legacy_route_and_kind_field(self):
        audio = self.directory / "reference.mp3"
        audio.write_bytes(b"audio-data")
        response = unittest.mock.Mock()
        response.__enter__ = lambda _self: _self
        response.__exit__ = lambda *_args: None
        response.read.return_value = b"{}"

        with patch.object(agk2video, "api_key", return_value="test-key"), \
                patch.object(agk2video, "urlopen", return_value=response) as urlopen:
            agk2video.multipart_request("audio", str(audio))

        request = urlopen.call_args.args[0]
        self.assertEqual(request.full_url, "https://llm.aigokey.com/v1/media/uploads")
        self.assertIn(b'name="kind"', request.data)
        self.assertIn(b"\r\naudio\r\n", request.data)

    def test_image_rejects_unsupported_type_and_oversized_multipart_body(self):
        unsupported = self.directory / "reference.bmp"
        unsupported.write_bytes(b"bmp")
        with self.assertRaisesRegex(agk2video.ClientError, "PNG、JPEG、WebP 或 GIF"):
            agk2video.multipart_request("image", str(unsupported))

        oversized = self.directory / "large.png"
        oversized.write_bytes(b"x" * agk2video.IMAGE_UPLOAD_LIMIT)
        with self.assertRaisesRegex(agk2video.ClientError, "含表单开销.*20 MiB"):
            agk2video.multipart_request("image", str(oversized))


if __name__ == "__main__":
    unittest.main()
