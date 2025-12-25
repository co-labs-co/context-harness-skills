#!/usr/bin/env python3
"""
OpenSCAD Script Validator

Validates OpenSCAD scripts for syntax errors by attempting to render them.
This uses the OpenSCAD CLI to compile the script and check for errors.

Usage:
    python3 validate_openscad.py <script.scad>

Returns:
    0 if valid (exits cleanly)
    1 if invalid (syntax or compilation errors)
"""

import sys
import subprocess
from pathlib import Path


def validate_openscad(script_path):
    """
    Validate an OpenSCAD script by attempting to compile it.

    Args:
        script_path: Path to the .scad file

    Returns:
        (bool, str): (is_valid, message)
    """
    script = Path(script_path)

    if not script.exists():
        return False, f"File not found: {script_path}"

    if script.suffix != ".scad":
        return False, f"Not a .scad file: {script_path}"

    # Check if openscad is available
    try:
        result = subprocess.run(
            ["openscad", "--version"], capture_output=True, text=True, timeout=5
        )
    except FileNotFoundError:
        return False, "OpenSCAD is not installed or not in PATH"
    except subprocess.TimeoutExpired:
        return False, "OpenSCAD command timed out"

    # Try to compile the script (preview mode for speed)
    try:
        result = subprocess.run(
            ["openscad", "-o", "/dev/null", str(script)],
            capture_output=True,
            text=True,
            timeout=30,
        )
    except subprocess.TimeoutExpired:
        return False, "OpenSCAD compilation timed out (script may be too complex)"

    # Check for errors
    if result.returncode != 0:
        # Parse error output
        stderr = result.stderr.strip()
        if "ERROR:" in stderr or "Syntax error" in stderr:
            return False, f"Compilation failed:\n{stderr}"
        return False, f"Compilation failed (exit code {result.returncode})"

    return True, "Valid OpenSCAD script"


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 validate_openscad.py <script.scad>")
        print("\nExample:")
        print("  python3 validate_openscad.py model.scad")
        sys.exit(1)

    script_path = sys.argv[1]
    print(f"🔍 Validating: {script_path}")

    is_valid, message = validate_openscad(script_path)

    if is_valid:
        print(f"✅ {message}")
        sys.exit(0)
    else:
        print(f"❌ {message}")
        sys.exit(1)


if __name__ == "__main__":
    main()
