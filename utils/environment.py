"""Deteksi lingkungan eksekusi untuk notebook.

Tujuannya agar setiap notebook mencatat secara jujur *di mana* dan *dengan apa*
kode dijalankan (versi Python, PyTorch, ketersediaan GPU, VRAM), sehingga hasil
eksperimen dapat ditafsirkan dan direproduksi.
"""

from __future__ import annotations

import importlib.metadata as md
import os
import platform
import sys

DEFAULT_PACKAGES = (
    "numpy",
    "torch",
    "transformers",
    "datasets",
    "sentence-transformers",
    "accelerate",
)


def in_colab() -> bool:
    """True bila berjalan di Google Colab."""
    return "google.colab" in sys.modules or "COLAB_RELEASE_TAG" in os.environ


def get_device(prefer_gpu: bool = True) -> str:
    """Kembalikan ``"cuda"``, ``"mps"``, atau ``"cpu"`` sesuai ketersediaan."""
    try:
        import torch
    except ImportError:
        return "cpu"
    if prefer_gpu and torch.cuda.is_available():
        return "cuda"
    if prefer_gpu and getattr(torch.backends, "mps", None) and torch.backends.mps.is_available():
        return "mps"
    return "cpu"


def _package_version(name: str) -> str | None:
    try:
        return md.version(name)
    except md.PackageNotFoundError:
        return None


def describe_environment(packages: tuple[str, ...] = DEFAULT_PACKAGES) -> dict:
    """Kumpulkan informasi lingkungan dalam bentuk ``dict`` (tanpa data rahasia)."""
    info: dict = {
        "python": platform.python_version(),
        "platform": platform.platform(),
        "colab": in_colab(),
        "device": get_device(),
        "packages": {p: _package_version(p) for p in packages},
        "gpu_name": None,
        "gpu_vram_gb": None,
    }
    try:
        import torch

        info["torch_cuda_build"] = torch.version.cuda
        if torch.cuda.is_available():
            props = torch.cuda.get_device_properties(0)
            info["gpu_name"] = props.name
            info["gpu_vram_gb"] = round(props.total_memory / 1024**3, 2)
    except ImportError:
        info["torch_cuda_build"] = None
    return info


def print_environment(packages: tuple[str, ...] = DEFAULT_PACKAGES) -> dict:
    """Cetak ringkasan lingkungan dan kembalikan ``dict``-nya."""
    info = describe_environment(packages)
    print(f"Python      : {info['python']}  ({info['platform']})")
    print(f"Google Colab: {info['colab']}")
    print(f"Perangkat   : {info['device']}"
          + (f"  | GPU: {info['gpu_name']} ({info['gpu_vram_gb']} GB)" if info["gpu_name"] else ""))
    print(f"Build CUDA  : {info.get('torch_cuda_build')}")
    for name, ver in info["packages"].items():
        print(f"  - {name:<22} {ver or 'tidak terpasang'}")
    return info


def has_min_vram(min_gb: float) -> bool:
    """True bila ada GPU CUDA dengan VRAM total >= ``min_gb``."""
    info = describe_environment(packages=())
    return bool(info["gpu_vram_gb"] and info["gpu_vram_gb"] >= min_gb)


def get_secret(name: str) -> str | None:
    """Ambil kunci API dari variabel lingkungan atau Colab *userdata*.

    Nilai rahasia tidak pernah dicetak. Kembalikan ``None`` bila tidak tersedia,
    sehingga sel yang membutuhkan API dapat dilewati dengan pesan yang jelas.
    """
    value = os.environ.get(name)
    if value:
        return value
    if in_colab():
        try:
            from google.colab import userdata  # type: ignore

            return userdata.get(name)
        except Exception:  # noqa: BLE001 - kunci tidak ada / akses ditolak
            return None
    return None
