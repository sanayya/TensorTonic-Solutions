import pandas as pd

def replace_values(data: dict, column: str, old_val: object, new_val: object) -> dict:
    """
    Returns data as a dictionary of updated lists and count as an integer.
    """
    df = pd.DataFrame(data)
    old_value_count = (df[column][df[column]==old_val]).count()
    df.replace(to_replace={column: old_val}, value=new_val, inplace=True)
    return {
        "data": df.to_dict("list"),
        "count": old_value_count
    }
