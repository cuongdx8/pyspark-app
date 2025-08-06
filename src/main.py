from pyspark.sql import SparkSession
from jobs.example_job import ExampleJob

def main():
    spark = SparkSession.builder \
        .appName("PySpark Application") \
        .getOrCreate()

    example_job = ExampleJob(spark)
    example_job.run()

    spark.stop()

if __name__ == "__main__":
    main()