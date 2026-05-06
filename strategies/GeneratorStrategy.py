from abc import ABC, abstractmethod
from typing import Iterator, Tuple


class GeneratorStrategy(ABC):

    @abstractmethod
    def generate_record(self) -> Tuple:
        pass

    @abstractmethod
    def get_record_generator(self, a: int, b: int) -> Iterator[Tuple]:
        pass