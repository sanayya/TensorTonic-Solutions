import pandas as pd

def change_dtype(data: dict, column: str, target_type: str) -> list:
    """
    Returns [dtypes_before, dtypes_after], both dictionaries of column names to dtype strings.
    """
    df = pd.DataFrame(data)
    old_df_dtype = dict(df.dtypes.astype(str))
    new_df = df.astype({column: target_type})
    new_df_dtype = dict(new_df.dtypes.astype(str))
    return [old_df_dtype, new_df_dtype]
