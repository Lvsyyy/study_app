"""Restart the running app in a detached process."""
import subprocess
import sys
from pathlib import Path


def app_root() -> Path:
    return Path(__file__).resolve().parent.parent


def launch_command():
    script = Path(sys.argv[0]).resolve()
    return [sys.executable, str(script), *sys.argv[1:]]


def detached_flags() -> int:
    """Process flags that let a child outlive the app on Windows."""
    if sys.platform == "win32":
        return subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS
    return 0


def start_detached(command, cwd):
    """Start a process that keeps running after the app closes."""
    return subprocess.Popen(
        command,
        cwd=cwd,
        creationflags=detached_flags(),
        start_new_session=(sys.platform == "darwin"),
    )


def relaunch():
    """Start a detached copy of the app. Returns True when it was started."""
    try:
        start_detached(launch_command(), app_root())
    except OSError:
        return False
    return True
