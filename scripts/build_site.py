"""Run unit tests and generate a static GitHub Pages test report & playground."""

from __future__ import annotations

import html
import io
import os
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
TESTS_DIR = ROOT_DIR / "tests"
SRC_DIR = ROOT_DIR / "src"
DIST_DIR = ROOT_DIR / "dist"


def run_test_suite() -> tuple[bool, int, str]:
    """Discover and execute unit tests, returning (passed, count, output)."""
    stream = io.StringIO()
    loader = unittest.TestLoader()
    suite = loader.discover(start_dir=str(TESTS_DIR), top_level_dir=str(ROOT_DIR))
    runner = unittest.TextTestRunner(stream=stream, verbosity=2)
    result = runner.run(suite)
    return result.wasSuccessful(), result.testsRun, stream.getvalue()


def list_src_modules() -> list[str]:
    """Return sorted module names currently present under src/."""
    if not SRC_DIR.is_dir():
        return []
    return sorted(
        path.name for path in SRC_DIR.glob("*.py") if path.name != "__init__.py"
    )


def render_html(passed: bool, total_tests: int, test_output: str, modules: list[str]) -> str:
    """Render a standalone HTML status report and math_utils interactive playground."""
    status_label = "PASSING" if passed else "FAILING"
    status_color = "#16a34a" if passed else "#dc2626"
    commit_sha = os.environ.get("GITHUB_SHA", "local")[:7]
    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    module_items = "".join(f"<li><code>src/{html.escape(mod)}</code></li>" for mod in modules)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>QAFaveoTesting - GitHub Deployment</title>
  <style>
    body {{ font-family: system-ui, -apple-system, sans-serif; max-width: 840px; margin: 2rem auto; padding: 0 1rem; color: #1f2937; line-height: 1.5; }}
    .badge {{ display: inline-block; padding: 0.25rem 0.65rem; border-radius: 999px; color: #fff; background: {status_color}; font-weight: 600; font-size: 0.85rem; }}
    .card {{ border: 1px solid #e5e7eb; border-radius: 8px; padding: 1.25rem; margin: 1rem 0; background: #fff; }}
    pre {{ background: #0f172a; color: #e2e8f0; padding: 1rem; border-radius: 6px; overflow-x: auto; font-size: 0.85rem; }}
    label {{ display: inline-block; margin-right: 0.75rem; }}
    input, select, button {{ padding: 0.4rem 0.6rem; margin: 0.25rem 0; }}
    button {{ cursor: pointer; background: #2563eb; color: #fff; border: none; border-radius: 4px; }}
    button:hover {{ background: #1d4ed8; }}
  </style>
</head>
<body>
  <h1>QAFaveoTesting <span class="badge">{status_label}</span></h1>
  <p>Commit: <code>{html.escape(commit_sha)}</code> | Generated: {html.escape(generated_at)} | Tests run: <strong>{total_tests}</strong></p>

  <div class="card">
    <h2>Deployed Modules</h2>
    <ul>{module_items}</ul>
  </div>

  <div class="card">
    <h2>Unit Test Output</h2>
    <pre>{html.escape(test_output)}</pre>
  </div>

  <div class="card">
    <h2>Interactive <code>math_utils</code> Tester</h2>
    <div>
      <label>A: <input id="valA" type="number" value="10" step="any"></label>
      <label>B: <input id="valB" type="number" value="2" step="any"></label>
      <label>Max (for clamp): <input id="valMax" type="number" value="10" step="any"></label>
    </div>
    <div>
      <select id="op">
        <option value="add">add(a, b)</option>
        <option value="subtract">subtract(a, b)</option>
        <option value="multiply">multiply(a, b)</option>
        <option value="divide">divide(a, b)</option>
        <option value="clamp">clamp(value=a, min=b, max=max)</option>
      </select>
      <button onclick="runOp()">Run</button>
    </div>
    <p>Result: <strong id="result">-</strong></p>
  </div>

  <div class="card">
    <h2>Interactive <code>rmm_windows</code> Checker (Issue #6)</h2>
    <div>
      <label>Platform:
        <select id="rmmPlatform">
          <option value="windows">windows</option>
          <option value="linux">linux</option>
          <option value="darwin">darwin</option>
        </select>
      </label>
      <label>Provider:
        <select id="rmmProvider">
          <option value="mesh">mesh</option>
          <option value="anydesk">anydesk</option>
          <option value="zoho">zoho</option>
          <option value="teamviewer">teamviewer</option>
        </select>
      </label>
      <label>Zoho Windows URL: <input id="rmmZohoUrl" type="text" value="https://assist.zoho.com/download?file_type=msi" size="34"></label>
      <button onclick="checkRmm()">Check Support</button>
    </div>
    <p>Supported: <strong id="rmmResult">-</strong></p>
  </div>

  <script>
    function checkRmm() {{
      const platform = document.getElementById("rmmPlatform").value;
      const provider = document.getElementById("rmmProvider").value;
      const zohoUrl = document.getElementById("rmmZohoUrl").value.trim();
      const map = {{
        mesh: ["linux", "darwin", "mac", "windows"],
        anydesk: ["linux", "windows"],
        teamviewer: ["linux"]
      }};
      let supported = false;
      if (provider === "zoho") {{
        supported = platform === "linux" || (platform === "windows" && zohoUrl.length > 0);
      }} else {{
        supported = (map[provider] || []).includes(platform);
      }}
      document.getElementById("rmmResult").textContent = supported ? "YES (supported)" : "NO (unsupported)";
    }}

    function runOp() {{
      const a = parseFloat(document.getElementById("valA").value);
      const b = parseFloat(document.getElementById("valB").value);
      const maxVal = parseFloat(document.getElementById("valMax").value);
      const op = document.getElementById("op").value;
      let out;
      try {{
        if (op === "add") out = a + b;
        else if (op === "subtract") out = a - b;
        else if (op === "multiply") out = a * b;
        else if (op === "divide") {{
          if (b === 0) throw new Error("ZeroDivisionError: cannot divide by zero");
          out = a / b;
        }} else if (op === "clamp") {{
          if (b > maxVal) throw new Error("ValueError: minimum must be <= maximum");
          out = Math.max(b, Math.min(a, maxVal));
        }}
        document.getElementById("result").textContent = String(out);
      }} catch (err) {{
        document.getElementById("result").textContent = err.message;
      }}
    }}
  </script>
</body>
</html>
"""


def main() -> int:
    passed, total_tests, output = run_test_suite()
    modules = list_src_modules()
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    html_content = render_html(passed, total_tests, output, modules)
    (DIST_DIR / "index.html").write_text(html_content, encoding="utf-8")
    print(output)
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
