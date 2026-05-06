from pyspark.sql.datasource import DataSourceStreamReader
from pyspark.sql.types import StructType
from typing import Dict, Iterator, Tuple
from math import ceil
from strategies.GeneratorContext import GeneratorContext
from strategies.DummyGeneratorStrategy import DummyGeneratorStrategy
from .RangeInputPartition import RangeInputPartition


class CustomStreamReader(DataSourceStreamReader):
    def __init__(self, schema: StructType, options: Dict[str, str]):
        super().__init__()
        self.current = 0
        self.schema = schema
        self.dataset = options.pop("dataset")
        self.microbatch_size = int(options.pop("microbatch_size", 10))
        self.partition_number = int(options.pop("partitions", 1))
        match self.dataset:
            case "dummy":
                self.generator_context = GeneratorContext(DummyGeneratorStrategy(options))
            case _:
                raise Exception(f"No strategy found for {self.dataset}")

    def initialOffset(self) -> Dict[str, int]:
        return {"offset": 0}

    def latestOffset(self) -> Dict[str, int]:
        self.current += self.microbatch_size
        return {"offset": self.current}

    def partitions(self, start: Dict[str, int], end: Dict[str, int]):
        start_offset, end_offset = start["offset"], end["offset"]
        div = ceil((end_offset - start_offset) / self.partition_number)
        return [RangeInputPartition(i, min(i + div, end_offset)) for i in range(start_offset, end_offset, div)]

    def commit(self, end: Dict[str, int]):
        pass

    def read(self, partition: RangeInputPartition) -> Iterator[Tuple]:
        start, end = partition.start, partition.end
        return self.generator_context.get_record_generator(start, end)
