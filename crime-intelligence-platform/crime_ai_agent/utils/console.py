import sys


def enable_utf8_console():
    """Attempt to set stdout/stderr encoding to utf-8 to avoid Windows console encoding errors."""
    try:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
        if hasattr(sys.stderr, "reconfigure"):
            sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass
