import ast
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]

class SecurityTests(unittest.TestCase):
    def test_python_syntax_and_tls(self):
        for name in ("workbuddy_daily.py", "workbuddy_login.py"):
            tree = ast.parse((ROOT / name).read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.keyword) and node.arg == "verify":
                    self.assertFalse(isinstance(node.value, ast.Constant) and node.value.value is False, name)

    def test_workflow(self):
        text = (ROOT / ".github/workflows/workbuddy.yml").read_text(encoding="utf-8")
        for required in ("contents: read", "persist-credentials: false", "::add-mask::", "secrets.BARK_URL", "secrets.WORKBUDDY_REFRESH_TOKEN", "workflow_dispatch:"):
            self.assertIn(required, text)
        for forbidden in ("contents: write", "git push", "actions/cache", "upload-artifact"):
            self.assertNotIn(forbidden, text)

    def test_ignore(self):
        rules = (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
        for name in ("wb_refresh_tokens.json", "wb_login_result.json", ".env", "*.log"):
            self.assertIn(name, rules)

if __name__ == "__main__":
    unittest.main()
