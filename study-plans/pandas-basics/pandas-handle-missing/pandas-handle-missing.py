import pandas as pd

def handle_missing(data: dict, fill_value: float) -> dict:
    """
    Returns null_counts as a dictionary of integers and cleaned_data as a dictionary of lists.
    """
    df = pd.DataFrame(data)
    null_count = dict(df.isna().sum())
    cleaned_data = df.fillna(fill_value).to_dict("list")
    return {
        "null_counts": null_count,
        "cleaned_data": cleaned_data
    }
