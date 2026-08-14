from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

ROOT = Path(__file__).resolve().parent.parent
APP = FastAPI(title="PWP JobHunt Demo", version="1.0.0")
app = APP
application = APP
handler = APP


def _demo_workspace() -> Path:
    """Vercel is read-only at the project root; run in /tmp instead."""
    tmp_root = Path(tempfile.gettempdir()) / "pwp_jobhunt_demo"
    if not tmp_root.exists():
        shutil.copytree(
            ROOT,
            tmp_root,
            ignore=shutil.ignore_patterns(".git", ".venv", "__pycache__", ".pytest_cache", "out"),
            dirs_exist_ok=True,
        )
    return tmp_root

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>PWP JobHunt Demo</title>
    <style>
      body { font-family: Arial, sans-serif; margin: 0; background: #f4f7fb; color: #152238; }
      .wrap { max-width: 1100px; margin: 40px auto; padding: 24px; }
      .card { background: white; border-radius: 18px; box-shadow: 0 14px 35px rgba(18,34,63,0.08); padding: 28px; }
      h1 { margin-top: 0; }
      .button { display: inline-block; background: linear-gradient(135deg, #0f172a, #2563eb); color: white; text-decoration: none; padding: 14px 22px; border-radius: 12px; font-weight: 700; cursor: pointer; border: none; }
      .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 18px; margin-top: 24px; }
      .stat { background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 14px; padding: 18px; }
      .label { color: #475569; font-size: 12px; text-transform: uppercase; letter-spacing: 0.08em; }
      .value { font-size: 2rem; font-weight: 700; margin-top: 8px; }
      .logs { background: #0f172a; color: #e2e8f0; border-radius: 14px; padding: 18px; white-space: pre-wrap; font-family: Consolas, monospace; margin-top: 20px; max-height: 480px; overflow: auto; }
      .status { margin-top: 20px; font-weight: 700; }
      .ok { color: #166534; }
      .err { color: #b91c1c; }
    </style>
  </head>
  <body>
    <div class="wrap">
      <div class="card">
        <h1>PWP JobHunt Demo</h1>
        <p>AI-powered job matching and digest generation, presented as a deployable demo experience.</p>
        <form action="/run-demo" method="post">
          <button class="button" type="submit">Run Demo</button>
        </form>

        <div class="grid">
          <div class="stat">
            <div class="label">Mode</div>
            <div class="value">Mock</div>
          </div>
          <div class="stat">
            <div class="label">Scoring</div>
            <div class="value">Keyword</div>
          </div>
          <div class="stat">
            <div class="label">Output</div>
            <div class="value">Digest</div>
          </div>
        </div>

        <div id="result" class="status">Status: Ready to run the demo.</div>
        <pre class="logs">Waiting for a run...</pre>
      </div>
    </div>
  </body>
</html>
"""


def run_jobhunt_mock() -> dict:
    workdir = _demo_workspace()
    cmd = [sys.executable, "-m", "jobhunt", "run", "--mock", "--scorer", "keyword"]
    env = os.environ.copy()
    env["PYTHONPATH"] = str(workdir) + os.pathsep + env.get("PYTHONPATH", "")
    result = subprocess.run(cmd, cwd=str(workdir), capture_output=True, text=True, env=env)
    return {
        "ok": result.returncode == 0,
        "stdout": result.stdout,
        "stderr": result.stderr,
        "digest_path": str(workdir / "out" / "digest.html"),
    }


@APP.get("/", response_class=HTMLResponse)
def homepage() -> str:
    return HTML_TEMPLATE


@APP.post("/run-demo")
def run_demo() -> dict:
    return run_jobhunt_mock()


@APP.get("/api/demo")
def demo_api() -> dict:
    return run_jobhunt_mock()


@APP.get("/health")
def health() -> dict:
    return {"status": "ok"}
