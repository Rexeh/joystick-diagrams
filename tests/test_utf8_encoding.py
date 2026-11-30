import subprocess
import sys


def test_custom_stylesheet_ignores_system_locale():
    """custom.css contains non-ASCII; reading it must not depend on the locale encoding (e.g. GBK)."""
    code = "from joystick_diagrams.utils import custom_stylesheet; assert '—' in custom_stylesheet()"
    result = subprocess.run(
        [
            sys.executable,
            "-X",
            "warn_default_encoding",
            "-W",
            "error::EncodingWarning",
            "-c",
            code,
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert result.returncode == 0, result.stderr
