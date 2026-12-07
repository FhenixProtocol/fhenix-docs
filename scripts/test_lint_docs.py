import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


LINTER = Path(__file__).with_name("lint-docs.py")
FRONTMATTER = "---\ntitle: Sample\ndescription: An example.\n---\n"


class CodeFenceTests(unittest.TestCase):
    def lint(self, body):
        with tempfile.TemporaryDirectory() as directory:
            page = Path(directory) / "sample.mdx"
            page.write_text(FRONTMATTER + body, encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(LINTER), str(page)],
                capture_output=True,
                text=True,
                check=False,
            )

    def test_shorter_marker_stays_inside_a_longer_fence(self):
        result = self.lint("````md\n```sh\n# example shell comment\n```\n````\n")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_marker_with_text_does_not_close_fence(self):
        result = self.lint("~~~md\n~~~example\n# literal heading\n~~~~\n")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_shorter_marker_leaves_fence_unclosed(self):
        result = self.lint("````md\n```\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn(":5: error [code-fence]", result.stdout)

    def test_longer_marker_closes_fence_and_resumes_linting(self):
        result = self.lint("~~~md\n````\n# inside code\n~~~~\n# actual heading\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn(":9: error [manual-h1]", result.stdout)
        self.assertNotIn(":7: error [manual-h1]", result.stdout)
        self.assertNotIn("[code-fence]", result.stdout)
