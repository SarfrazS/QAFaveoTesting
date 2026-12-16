"""Unit tests for scripts.build_site."""

import unittest

from scripts.build_site import list_src_modules, render_html


class TestBuildSite(unittest.TestCase):
    def test_lists_windows_rmm_module(self) -> None:
        modules = list_src_modules()
        self.assertIn("rmm_windows.py", modules)
        self.assertIn("math_utils.py", modules)

    def test_render_html_includes_rmm_checker(self) -> None:
        doc = render_html(True, 8, "OK", ["math_utils.py", "rmm_windows.py"])
        self.assertIn("PASSING", doc)
        self.assertIn("rmm_windows", doc)
        self.assertIn("checkRmm()", doc)


if __name__ == "__main__":
    unittest.main()
