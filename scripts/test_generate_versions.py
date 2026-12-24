import errno
import io
import json
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate_versions as gv


class _FakeResponse:
    def __init__(self, body):
        self._buf = io.BytesIO(body.encode("utf-8"))

    def read(self):
        return self._buf.read()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


class TestGenerateVersionsGuards(unittest.TestCase):
    def test_fetch_url_retries_eaddrnotavail_with_ipv4(self):
        err49 = urllib.error.URLError(OSError(errno.EADDRNOTAVAIL, "Can't assign requested address"))
        fake_opener = mock.MagicMock()
        fake_opener.open.return_value = _FakeResponse('[{"name": "radarr"}]')

        with (
            mock.patch.object(gv, "get_github_token", return_value=None),
            mock.patch.object(gv.urllib.request, "urlopen", side_effect=err49) as mock_open,
            mock.patch.object(gv, "_build_ipv4_opener", return_value=fake_opener) as mock_v4,
            mock.patch.object(gv.time, "sleep"),
        ):
            out = gv.fetch_url("https://api.github.com/orgs/daemonless/repos", required=True)

        self.assertEqual(out, '[{"name": "radarr"}]')
        self.assertEqual(mock_open.call_count, 1)
        self.assertEqual(mock_v4.call_count, 1)
        self.assertEqual(fake_opener.open.call_count, 1)

    def test_fetch_url_required_raises_after_retries(self):
        err = urllib.error.URLError(OSError(errno.EADDRNOTAVAIL, "Can't assign requested address"))
        fake_opener = mock.MagicMock()
        fake_opener.open.side_effect = err

        with (
            mock.patch.object(gv, "get_github_token", return_value=None),
            mock.patch.object(gv.urllib.request, "urlopen", side_effect=err),
            mock.patch.object(gv, "_build_ipv4_opener", return_value=fake_opener),
            mock.patch.object(gv.time, "sleep"),
        ):
            with self.assertRaises(RuntimeError):
                gv.fetch_url("https://api.github.com/orgs/daemonless/repos", retries=3, required=True)

    def test_list_repos_raises_on_page1_failure(self):
        with mock.patch.object(gv, "fetch_url", side_effect=RuntimeError("boom")):
            with self.assertRaises(RuntimeError):
                gv.list_repos()

    def test_list_repos_raises_on_page2_failure(self):
        page1 = json.dumps([{"name": f"app-{i}"} for i in range(100)])
        with mock.patch.object(gv, "fetch_url", side_effect=[page1, RuntimeError("page2 failed")]):
            with self.assertRaises(RuntimeError):
                gv.list_repos()

    def test_main_refuses_empty_and_preserves_existing_output(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "daemonless-versions.json"
            sentinel = '{"services": {"keep": {"upstream": "1.0"}}}\n'
            out.write_text(sentinel, encoding="utf-8")

            with (
                mock.patch.object(gv, "list_repos", return_value=["radarr"]),
                mock.patch.object(gv, "process_service", return_value=None),
            ):
                with self.assertRaises(SystemExit) as ctx:
                    gv.main(["--output", str(out)])

            self.assertEqual(ctx.exception.code, 1)
            self.assertEqual(out.read_text(encoding="utf-8"), sentinel)

    def test_main_refuses_below_min_services(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "daemonless-versions.json"
            with (
                mock.patch.object(gv, "list_repos", return_value=["a", "b"]),
                mock.patch.object(gv, "process_service", return_value={"upstream": "1.0"}),
            ):
                with self.assertRaises(SystemExit) as ctx:
                    gv.main(["--output", str(out), "--min-services", "50"])

            self.assertEqual(ctx.exception.code, 1)
            self.assertFalse(out.exists())

    def test_main_refuses_shrink_unless_allowed(self):
        with tempfile.TemporaryDirectory() as td:
            prev = Path(td) / "prev.json"
            out = Path(td) / "out.json"
            prev_services = {f"app-{i}": {"upstream": "1.0"} for i in range(100)}
            prev.write_text(json.dumps({"services": prev_services}), encoding="utf-8")
            repos = [f"app-{i}" for i in range(70)]

            with (
                mock.patch.object(gv, "list_repos", return_value=repos),
                mock.patch.object(gv, "process_service", return_value={"upstream": "1.0"}),
            ):
                with self.assertRaises(SystemExit) as ctx:
                    gv.main(["--previous", str(prev), "--output", str(out)])
                self.assertEqual(ctx.exception.code, 1)
                self.assertFalse(out.exists())

                gv.main(["--previous", str(prev), "--output", str(out), "--allow-shrink"])

            data = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(len(data["services"]), 70)
            self.assertEqual(data["schema_version"], 2)


if __name__ == "__main__":
    unittest.main()
