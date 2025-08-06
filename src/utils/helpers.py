def load_data(file_path, spark):
    """
    Load data from a specified file path into a Spark DataFrame.
    
    :param file_path: Path to the data file.
    :param spark: Spark session object.
    :return: Spark DataFrame containing the loaded data.
    """
    return spark.read.csv(file_path, header=True, inferSchema=True)

def save_data(dataframe, output_path):
    """
    Save a Spark DataFrame to a specified output path.
    
    :param dataframe: Spark DataFrame to be saved.
    :param output_path: Path where the DataFrame will be saved.
    """
    dataframe.write.csv(output_path, header=True)