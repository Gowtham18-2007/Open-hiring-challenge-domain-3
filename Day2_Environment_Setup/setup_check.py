# Day 2 - Development Environment Verification Script
# Checks Python runtime version, OS platform, and Git availability.

import platform
import shutil
import subprocess
import sys


def check_environment():
    print("=== Day 2: Environment Setup Verification ===")
    print("Python Version :", sys.version.split()[0])
    print("Executable     :", sys.executable)
    print("OS Platform    :", platform.system(), platform.release())

    # Check if Git is accessible from the command line
    git_path = shutil.which("git")
    if git_path:
        try:
            res = subprocess.run(["git", "--version"], capture_output=True, text=True, check=True)
            print("Git Status     : Installed ->", res.stdout.strip())
        except Exception as exc:
            print("Git Status     : Error checking version ->", exc)
    else:
        print("Git Status     : Not found in PATH")

    # Check if VS Code CLI is accessible
    code_path = shutil.which("code")
    print("VS Code CLI    :", code_path if code_path else "Installed via GUI / Not in PATH")
    print("Environment check completed cleanly.")


if __name__ == "__main__":
    check_environment()
