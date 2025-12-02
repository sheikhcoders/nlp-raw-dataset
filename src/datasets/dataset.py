import pyarrow as pa

class Dataset:
    def __init__(self, table: pa.Table):
        self.data = table

    def __repr__(self):
        return f"Dataset({self.data})"
