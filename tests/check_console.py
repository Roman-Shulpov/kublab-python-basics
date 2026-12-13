"""Verify every checker without contacting the live KubLab server."""
import contextlib
import importlib.util
import io
import subprocess
import tempfile
from pathlib import Path
from unittest.mock import MagicMock, patch

ROOT = Path(__file__).resolve().parents[1]
CHECKERS = sorted(ROOT.glob("module-*/lesson-*/TaskTests.py"))
assert sorted(int(path.parent.name.split("-")[1]) for path in CHECKERS) == list(range(1, 73))

for index, path in enumerate(CHECKERS):
    spec = importlib.util.spec_from_file_location(f"kublab_checker_{index}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    with tempfile.TemporaryDirectory() as directory:
        solution = Path(directory) / "main.py"
        solution.write_text("# simulated learner solution\n", encoding="utf-8")
        module.SOURCE = solution
        module.COLOR = False
        output = io.StringIO()
        response = MagicMock()
        response.__enter__.return_value.read.return_value = b"ABCD-1234-5678"
        results = [subprocess.CompletedProcess([], 0, expected, "") for _, expected in module.PUBLIC_CASES]
        with contextlib.redirect_stdout(output), patch.object(module.subprocess, "run", side_effect=results) as local, patch.object(module, "urlopen", return_value=response) as remote:
            assert module.check() == 0, path
            assert local.call_count == len(module.PUBLIC_CASES), path
            remote.assert_called_once()
        log = output.getvalue()
        for marker in ("01  Локальная проверка", "02  Серверная проверка", "03  Результат · 100%", "КОД ЗАЧЁТА: ABCD-1234-5678"):
            assert marker in log, (path, marker)
        assert "\033[" not in log, path
        output = io.StringIO()
        with contextlib.redirect_stdout(output), patch.object(module.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, "__incorrect_kublab_test_output__", "")), patch.object(module, "urlopen") as remote:
            assert module.check() == 1, path
            remote.assert_not_called()
        assert "Ответ не совпал" in output.getvalue(), path
        assert "КОД ЗАЧЁТА:" not in output.getvalue(), path
print(f"Verified success and failure console flows in {len(CHECKERS)} Python tasks.")
