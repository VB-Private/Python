import builtins
import contextlib
import importlib
from io import StringIO
import sys


def _run_module_with_inputs(versicherung, arzneimittel, monkeypatch):
    """Reload farbe.py with patched inputs so the script prints once per test."""
    inputs = [versicherung, arzneimittel]
    monkeypatch.setattr(builtins, "input", lambda prompt="": inputs.pop(0))

    captured = StringIO()
    with contextlib.redirect_stdout(captured):
        if "farbe" in sys.modules:
            importlib.reload(sys.modules["farbe"])
        else:
            importlib.import_module("farbe")

    return captured.getvalue()


def get_output_for(versicherung, arzneimittel, monkeypatch):
    """Return the last non-empty line printed by farbe.py for given inputs."""
    output = _run_module_with_inputs(versicherung, arzneimittel, monkeypatch)
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    return lines[-1] if lines else ""


def test_gesetzlich_verschreibungspflichtig(monkeypatch):
    result = get_output_for("gesetzlich", "verschreibungspflichtig", monkeypatch)
    assert result == "rosa"


def test_gesetzlich_betaeubungsmittel(monkeypatch):
    result = get_output_for("gesetzlich", "Betäubungsmittel", monkeypatch)
    assert result == "gelb"


def test_privat_betaeubungsmittel(monkeypatch):
    result = get_output_for("privat", "Betäubungsmittel", monkeypatch)
    assert result == "gelb"


def test_gesetzlich_nicht_verschreibungspflichtig(monkeypatch):
    result = get_output_for("gesetzlich", "nicht verschreibungspflichtig", monkeypatch)
    assert result == "grün"


def test_privat_verschreibungspflichtig(monkeypatch):
    result = get_output_for("privat", "verschreibungspflichtig", monkeypatch)
    assert result == "blau"


