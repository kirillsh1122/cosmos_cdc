from pyspark.sql.types import StructType, StructField, StringType, IntegerType, TimestampType


dummy_custom_test_schema = StructType(
    [
        StructField("partition_key", StringType()),
        StructField("control_attribute", StringType()),
        StructField("side_attribute", IntegerType()),
        StructField("update_timestamp_utc", TimestampType()),
    ]
)