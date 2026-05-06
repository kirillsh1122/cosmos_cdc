from pyspark.sql.datasource import DataSource
from pyspark.sql.types import StructType
from .CustomStreamReader import CustomStreamReader
from strategies.constants.dummy_custom_constants import dummy_custom_test_schema


class CustomStreamDataSource(DataSource):

    @classmethod
    def name(cls):
        return "DummyCustomStreamSample"

    def schema(self):
        return dummy_custom_test_schema

    def streamReader(self, schema: StructType):
        return CustomStreamReader(schema, self.options)
