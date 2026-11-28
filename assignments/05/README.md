# Spark

`RDD`: Resilient Distributed Dataset

## Installation

2 ways:

- `mise use spark`
- `uv add pyspark` (and `uv add psutil` for better spilling...?)

## Submit a pyspark job locally

```
spark-submit --master "local[*]" assignments/05/word_count.py
```
