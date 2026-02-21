from itertools import groupby
from pyspark.sql import SparkSession

# Initialize Spark
spark = SparkSession.builder.appName("CharCountSimple").getOrCreate()

# Input string
input_str = "aaabbbccd"

# Use groupby to count consecutive characters
output_str = "".join([char + str(len(list(group))) for char, group in groupby(input_str)])

print(output_str)