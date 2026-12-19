"""Utilitas bersama untuk notebook reproduksi *Transformers in Action*.

Modul:
- ``environment``: deteksi perangkat (CPU/GPU/Colab), versi paket, dan akses rahasia.
- ``common``: fungsi bantu umum (seed, hitung parameter, timer, softmax, estimasi memori).
"""

from .common import (  # noqa: F401
    Timer,
    count_parameters,
    estimate_weight_memory_gb,
    format_bytes,
    set_seed,
    skip_notice,
    softmax,
)
from .environment import (  # noqa: F401
    describe_environment,
    get_device,
    get_secret,
    has_min_vram,
    in_colab,
    print_environment,
)
