# Configuration settings for the PySpark application

SPARK_APP_NAME = "MyPySparkApp"
SPARK_MASTER = "local[*]"

# Spark configurations
SPARK_CONFIG = {
    "spark.executor.memory": "2g",
    "spark.driver.memory": "2g",
    "spark.sql.shuffle.partitions": "4",
}

# Application parameters
APP_PARAMS = {
    "input_path": "/path/to/input/data",
    "output_path": "/path/to/output/data",
    "log_level": "INFO",
}