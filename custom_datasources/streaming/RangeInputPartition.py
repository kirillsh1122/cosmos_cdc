from pyspark.sql.datasource import InputPartition
from dataclasses import dataclass


@dataclass
class RangeInputPartition(InputPartition):
    start: int
    end: int
