from typing import Iterator, Tuple
from strategies.GeneratorStrategy import GeneratorStrategy


class GeneratorContext:

    def __init__(self, strategy: GeneratorStrategy) -> None:
        self._strategy = strategy

    @property
    def strategy(self) -> GeneratorStrategy:
        return self._strategy

    @strategy.setter
    def strategy(self, strategy: GeneratorStrategy) -> None:
        self._strategy = strategy

    def get_record_generator(self, a: int, b:int) -> Iterator[Tuple[str,]]:
        return self._strategy.get_record_generator(a, b)
