class ExampleJob:
    def __init__(self, spark):
        self.spark = spark

    def run(self):
        # Example data processing job
        data = self.spark.read.csv("input_data.csv", header=True, inferSchema=True)
        processed_data = data.groupBy("column_name").count()
        processed_data.write.csv("output_data.csv", header=True)