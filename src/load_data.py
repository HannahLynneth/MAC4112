#Load the .mat datasets

import argparse
import numpy as np
import pandas as pd
from pathlib import Path
import mat73

def load_mat_file(filepath):
    filepath = Path(filepath)

    #Extract the .mat file data
    data = mat73.loadmat(filepath)
    #print(list(data.keys())[0])

    if not data:
        raise ValueError(f'Empty dictionary returned')

    #Store data as a DataFrame
    dataset = pd.DataFrame(data[list(data.keys())[0]])
    #print(dataset)

    #Extract all sensors
    sensors = list(dataset.keys())
    #print(sensors)

    #Extract condition label
    filename = filepath.stem
    condition = filename.split('_')[-1]
    #print(condition)

    return dataset, sensors, condition