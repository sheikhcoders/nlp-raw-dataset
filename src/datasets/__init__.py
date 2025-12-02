from .dataset import Dataset
import pyarrow.csv as pv

def load_dataset(path: str) -> Dataset:
    """Loads a dataset from a CSV file.

    Args:
        path (str): The path to the CSV file.

    Returns:
        Dataset: The loaded dataset.
    """
    table = pv.read_csv(path)
    return Dataset(table)
