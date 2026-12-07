import pandas as pd

def iloc_selection(data: dict, row: int, col: int) -> list:
    """
    Returns [element, row_values, col_values], with both value sequences as lists.
    """
    df = pd.DataFrame(data)
    loc_0_0 = df.iloc[row, col]
    selected_row = df.iloc[row].to_list()
    selected_col = df.iloc[:, col].to_list()
    return [loc_0_0, selected_row, selected_col]
