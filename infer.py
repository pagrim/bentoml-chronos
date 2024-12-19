import bentoml
from sktime.datasets import load_tsf_to_dataframe
import pandas as pd
import torch
import numpy as np

def load_data() -> pd.DataFrame:
    df, _ = load_tsf_to_dataframe('data/traffic_hourly_dataset.tsf', return_type='default_tsf')
    df.set_index('series_name', inplace=True)
    return df

def build_context(df: pd.DataFrame, num_timeseries: int, ts_length: int) -> torch.Tensor:
    return torch.stack([torch.tensor(v[:ts_length]) for _, v in df.iloc[0:num_timeseries].series_value.items()])

if __name__ == '__main__':
    df = load_data()
    context = build_context(df=df, num_timeseries=5, ts_length=168)

    with bentoml.SyncHTTPClient("http://localhost:3000") as client:
        result = client.predict(
            predict_context=context, prediction_length=24, num_samples=1
        )

    print(result)
