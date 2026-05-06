from typing import Dict, Tuple, Iterator, NamedTuple
from datetime import datetime
from .GeneratorStrategy import GeneratorStrategy
import random
from collections import namedtuple


class DummyGeneratorStrategy(GeneratorStrategy):

    Record = namedtuple("Record", ["partition_key", "control_attribute", "side_attribute", "update_timestamp_utc"])
    
    def __init__(self, options: Dict[str, str]):
        self.options = options
    
    def generate_record(self) -> NamedTuple:
        record = self.Record(
            partition_key = random.choice(["AAA", "BBB", "CCC", "DDD", "EEE"]),
            control_attribute = random.choice(["A1", "B2", "C3", "D4", "E5"]),
            side_attribute = random.randint(100, 1000),
            update_timestamp_utc = datetime.now()
        )
        return record

    def get_record_generator(self, a: int, b: int) -> Iterator[Tuple]:
        for i in range(a, b):
            yield self.generate_record()
