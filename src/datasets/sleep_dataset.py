"""Sleep Stage 1 vs Stage 2 dataset adapter for the Group Resonance Network."""

from __future__ import annotations

import numpy as np
from src.datasets.base_dataset import BaseEEGDataset, load_npz


class SleepStageDataset(BaseEEGDataset):
    """
    Dataset adapter for binary sleep stage classification (Stage 1 vs Stage 2).

    Labels
    ------
      0  ->  Stage 1
      1  ->  Stage 2

    Parameters
    ----------
    npz_path : str
        Path to the canonical NPZ file produced by prepare_grn_data.py.
        Required keys: x [N, C, T], y [N], subject_id [N]
    input_mode : str
        'raw' (default) since our NPZ contains raw EEG [N, C, T].
        Use 'features' if you have run DE feature extraction first.
    """

    CLASS_NAMES = ['Stage 1', 'Stage 2']

    def __init__(self, npz_path: str, input_mode: str = "raw") -> None:
        data = load_npz(npz_path)

        x          = data['x'].astype(np.float32)    # [N, C, T]
        y          = data['y'].astype(np.int64)
        subject_id = data['subject_id'].astype(np.int64)

        super().__init__(
            x           = x,
            y           = y,
            subject_id  = subject_id,
            name        = "sleep",
            class_names = self.CLASS_NAMES,
            input_mode  = input_mode,
        )