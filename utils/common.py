"""Fungsi bantu umum yang dipakai lintas bab."""

from __future__ import annotations

import os
import random
import time

import numpy as np


def set_seed(seed: int = 42) -> None:
    """Tetapkan seed untuk ``random``, NumPy, dan PyTorch (bila ada) agar hasil dapat diulang."""
    random.seed(seed)
    np.random.seed(seed)
    os.environ["PYTHONHASHSEED"] = str(seed)
    try:
        import torch

        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
    except ImportError:
        pass


def softmax(x, axis: int = -1) -> np.ndarray:
    """Softmax yang stabil secara numerik (mengurangi nilai maksimum sebelum ``exp``)."""
    x = np.asarray(x, dtype=np.float64)
    z = x - np.max(x, axis=axis, keepdims=True)
    e = np.exp(z)
    return e / np.sum(e, axis=axis, keepdims=True)


def count_parameters(model) -> dict:
    """Hitung parameter total dan parameter yang dapat dilatih pada ``torch.nn.Module``."""
    total = sum(p.numel() for p in model.parameters())
    trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
    return {"total": total, "trainable": trainable,
            "trainable_pct": 100.0 * trainable / total if total else 0.0}


def estimate_weight_memory_gb(n_params: float, bits: int) -> float:
    """Perkiraan memori *bobot saja* (tanpa aktivasi/optimizer) dalam GiB."""
    if bits <= 0:
        raise ValueError("bits harus positif")
    return n_params * bits / 8 / 1024**3


def format_bytes(n: float) -> str:
    """Format jumlah byte menjadi string yang mudah dibaca (B, KB, MB, GB)."""
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if abs(n) < 1024 or unit == "TB":
            return f"{n:.2f} {unit}"
        n /= 1024
    return f"{n:.2f} TB"


def skip_notice(reason: str, how_to_run: str = "") -> str:
    """Pesan standar ketika sebuah sel sengaja tidak dieksekusi (mis. butuh GPU/API)."""
    msg = f"[DILEWATI] {reason}"
    if how_to_run:
        msg += f"\n  Cara menjalankan: {how_to_run}"
    print(msg)
    return msg


class Timer:
    """Context manager sederhana untuk mengukur durasi (detik)."""

    def __init__(self, label: str = "", verbose: bool = True):
        self.label = label
        self.verbose = verbose
        self.elapsed = 0.0

    def __enter__(self):
        self._start = time.perf_counter()
        return self

    def __exit__(self, *exc):
        self.elapsed = time.perf_counter() - self._start
        if self.verbose:
            print(f"{self.label or 'Durasi'}: {self.elapsed:.3f} s")
        return False
