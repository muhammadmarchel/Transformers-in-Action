"""Uji unit untuk paket ``utils``. Jalankan dari root repo: ``python -m pytest -q``."""

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from utils.common import (  # noqa: E402
    Timer,
    count_parameters,
    estimate_weight_memory_gb,
    format_bytes,
    set_seed,
    skip_notice,
    softmax,
)
from utils.environment import describe_environment, get_device, get_secret  # noqa: E402


def test_softmax_sums_to_one_and_is_stable():
    x = np.array([[1000.0, 1001.0, 1002.0], [0.0, 0.0, 0.0]])
    p = softmax(x, axis=-1)
    assert np.allclose(p.sum(axis=-1), 1.0)
    assert np.all(np.isfinite(p))
    assert np.allclose(p[1], 1 / 3)


def test_set_seed_makes_numpy_and_torch_reproducible():
    set_seed(123)
    a = np.random.rand(3)
    set_seed(123)
    b = np.random.rand(3)
    assert np.allclose(a, b)
    torch = pytest.importorskip("torch")
    set_seed(7)
    t1 = torch.rand(2)
    set_seed(7)
    t2 = torch.rand(2)
    assert torch.equal(t1, t2)


def test_count_parameters_respects_requires_grad():
    torch = pytest.importorskip("torch")
    layer = torch.nn.Linear(4, 3)  # 4*3 + 3 = 15 parameter
    assert count_parameters(layer)["total"] == 15
    layer.bias.requires_grad_(False)
    stats = count_parameters(layer)
    assert stats["trainable"] == 12
    assert stats["trainable_pct"] == pytest.approx(80.0)


def test_estimate_weight_memory():
    # 7 miliar parameter pada 16 bit ~ 13.04 GiB
    assert estimate_weight_memory_gb(7e9, 16) == pytest.approx(13.04, rel=1e-3)
    assert estimate_weight_memory_gb(7e9, 4) == pytest.approx(3.26, rel=1e-3)
    with pytest.raises(ValueError):
        estimate_weight_memory_gb(1e9, 0)


def test_format_bytes():
    assert format_bytes(512) == "512.00 B"
    assert format_bytes(1024**2) == "1.00 MB"


def test_skip_notice_and_timer(capsys):
    msg = skip_notice("butuh GPU", "jalankan di Colab")
    assert msg.startswith("[DILEWATI] butuh GPU")
    with Timer("uji", verbose=False) as t:
        sum(range(1000))
    assert t.elapsed >= 0
    assert "[DILEWATI]" in capsys.readouterr().out


def test_parse_phrasebank_lines():
    from utils.data import LABELS, parse_phrasebank_lines

    lines = ["Sales rose 5 % .@positive", "", "Profit @ fell sharply .@negative", "no label here"]
    out = parse_phrasebank_lines(lines)
    assert out["sentence"] == ["Sales rose 5 % .", "Profit @ fell sharply ."]  # '@' di kalimat aman (rsplit)
    assert [LABELS[i] for i in out["label"]] == ["positive", "negative"]


def test_environment_helpers(monkeypatch):
    assert get_device() in {"cpu", "cuda", "mps"}
    info = describe_environment(packages=("numpy",))
    assert info["packages"]["numpy"] is not None
    monkeypatch.setenv("TIA_DUMMY_SECRET", "x")
    assert get_secret("TIA_DUMMY_SECRET") == "x"
    monkeypatch.delenv("TIA_DUMMY_SECRET")
    assert get_secret("TIA_DUMMY_SECRET") is None
