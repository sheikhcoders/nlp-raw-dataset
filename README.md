# nlp-raw-dataset
Datasets is a library for easily accessing and sharing AI datasets for Audio, Computer Vision, and Natural Language Processing (NLP) tasks.

## Usage

To load a dataset from a CSV file, you can use the `load_dataset` function:

```python
from datasets import load_dataset

dataset = load_dataset("path/to/your/dataset.csv")
print(dataset)
```

This will create a `Dataset` object that you can use to process your data.
