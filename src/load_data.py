# load datasets

import argparse
import numpy as np
import pandas as pd
from pathlib import Path
import h5py
import mat73

def load_mat_file(filepath) -> dict:
    filepath = Path(filepath)
    data = mat73.loadmat(filepath)
    #print(list(data.keys())[0])

    if not data:
        raise ValueError(f'Empty dictionary returned')
    
    dataset = pd.DataFrame(data[list(data.keys())[0]])
    print(dataset)

    sensors = list(dataset.keys())
    print(sensors)

    return dataset, sensors