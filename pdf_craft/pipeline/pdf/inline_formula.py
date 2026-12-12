"""Optional MathJax renderer for inline PDF formula fragments."""

import base64
import json
import os
import subprocess
from dataclasses import dataclass
from math import isfinite
from pathlib import Path
from shutil import which


_HELPER = Path(__file__).with_name("inline_formula.cjs")
_TIMEOUT_SECONDS = 5
_MAX_FORMULA_LENGTH = 4096
_MAX_RESPONSE_BYTES = 1024 * 1024


@dataclass(frozen=True)
class FormulaFragment:
    """A cropped, transparent vector-PDF formula and its point metrics."""

    pdf: bytes
    width: float
    height: float
    descent: float


class InlineFormulaPDFRenderer:
    """Cache optional MathJax output by formula and requested point size."""

    def __init__(self) -> None:
        module_dir = os.environ.get("PDF_CRAFT_MATHJAX_DIR")
        self._module_dir = Path(module_dir) if module_dir else None
        self._node = which("node") if self._module_dir else None
        self._available: bool | None = None
        self._cache: dict[tuple[str, float], FormulaFragment | None] = {}

    @property
    def available(self) -> bool:
        if self._available is None:
            if self._node is None or self._module_dir is None or not self._module_dir.is_absolute():
                self._available = False
            else:
                self._available = self._render("x", 10) is not None
        return self._available

    def render(self, latex: str, point_size: float) -> FormulaFragment | None:
        """Return a vector fragment, or request plain-text fallback."""
        if not latex or len(latex) > _MAX_FORMULA_LENGTH or not 0 < point_size <= 256:
            return None
        key = (latex, point_size)
        if key not in self._cache:
            self._cache[key] = self._render(*key) if self.available else None
        return self._cache[key]

    def _render(self, latex: str, point_size: float) -> FormulaFragment | None:
        if self._node is None or self._module_dir is None:
            return None
        try:
            result = subprocess.run(
                [self._node, "--max-old-space-size=256", str(_HELPER), str(self._module_dir)],
                input=json.dumps({"latex": latex, "pointSize": point_size}).encode("ascii"),
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                timeout=_TIMEOUT_SECONDS,
                check=True,
            )
            if len(result.stdout) > _MAX_RESPONSE_BYTES:
                return None
            response = json.loads(result.stdout)
            pdf = base64.b64decode(response["pdf"], validate=True)
            width, height, descent = (float(response[key]) for key in ("width", "height", "descent"))
            if (
                not pdf.startswith(b"%PDF-")
                or not all(isfinite(metric) for metric in (width, height, descent))
                or width <= 0 or height <= 0 or not 0 <= descent <= height
            ):
                return None
            return FormulaFragment(pdf, width, height, descent)
        except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError):
            return None
