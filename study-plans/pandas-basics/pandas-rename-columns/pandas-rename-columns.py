import pandas as pd

def rename_columns(data: dict, rename_map: dict) -> dict:
    """
    Returns a dictionary mapping renamed column names to their value lists.
    """
    df = pd.DataFrame(data)
    new_df = df.rename(columns=rename_map)
    return new_df.to_dict("list")
