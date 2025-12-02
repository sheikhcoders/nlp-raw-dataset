from datasets import load_dataset
import pyarrow as pa

def test_load_dataset_csv():
    dataset = load_dataset("tests/sample.csv")
    expected_data = {
        "name": ["Alice", "Bob", "Charlie"],
        "age": [30, 25, 35],
    }
    expected_table = pa.Table.from_pydict(expected_data)
    assert dataset.data == expected_table
