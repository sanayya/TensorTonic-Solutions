import pandas as pd

def drop_duplicates(data: dict) -> list:
    """
    Returns [rows_before, rows_after, cleaned_data], with integer counts and a dictionary of lists.
    """
    df = pd.DataFrame(data)
    total_duplicate = (df.duplicated()).sum()
    new_df = df.drop_duplicates().to_dict("list")
    return [len(df), len(df)-total_duplicate, new_df]
