"""Extract numbered samples from one local SpookyBench Parquet shard."""
import argparse
from pathlib import Path

import pyarrow.parquet as pq

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('shard')
parser.add_argument('directory', type=Path)
args = parser.parse_args()
args.directory.mkdir()
with (args.directory / 'key.tsv').open('w', encoding='utf8') as key:
    for i, batch in enumerate(pq.ParquetFile(args.shard).iter_batches(batch_size=1)):
        if i not in (11, 20, 31, 42, 53, 61):
            continue
        row = batch.to_pylist()[0]
        suffix = Path(row['relative_path']).suffix.lower()
        (args.directory / f'{i}{suffix}').write_bytes(row['file']['bytes'])
        print(i, row['relative_path'], sep='\t', file=key)
