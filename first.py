import os
import urllib.request
import ssl

from pyspark.sql.utils import capture_sql_exception

data_dir = "data"
os.makedirs(data_dir, exist_ok=True)

data_dir1 = "hadoop/bin"
os.makedirs(data_dir1, exist_ok=True)

hadoop_home = os.path.abspath("hadoop")   # <-- absolute path
os.makedirs(os.path.join(hadoop_home, "bin"), exist_ok=True)


# ======================================================================================

from pyspark import SparkConf, SparkContext
from pyspark.sql import SparkSession
from pyspark.sql.functions import *
import sys
import os
import urllib.request
import ssl

python_path = sys.executable
os.environ['PYSPARK_PYTHON'] = python_path
os.environ['HADOOP_HOME'] = hadoop_home
os.environ['JAVA_HOME'] = r'C:\Users\sreed\.jdks\corretto-1.8.0_462'        #  <----- 🔴JAVA PATH🔴
######################🔴🔴🔴################################

#os.environ['PYSPARK_SUBMIT_ARGS'] = '--packages com.datastax.spark:spark-cassandra-connector_2.12:3.5.1 pyspark-shell'
#os.environ['PYSPARK_SUBMIT_ARGS'] = '--packages org.apache.spark:spark-avro_2.12:3.5.4 pyspark-shell'
#os.environ['PYSPARK_SUBMIT_ARGS'] = '--packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.4 pyspark-shell'


conf = SparkConf().setAppName("pyspark").setMaster("local[*]").set("spark.driver.host","localhost").set("spark.default.parallelism", "1")
sc = SparkContext(conf=conf)

spark = SparkSession.builder.getOrCreate()

spark.read.format("csv").load("data/test.txt").toDF("Success").show(20, False)


##################🔴🔴🔴🔴🔴🔴 -> DONT TOUCH ABOVE CODE -- TYPE BELOW ####################################

from pyspark.sql import SparkSession
spark = SparkSession.builder.getOrCreate()

foodDF = spark.sparkContext.parallelize([
    (1, "Veg Biryani"),
    (2, "Veg Fried Rice"),
    (3, "Kaju Fried Rice"),
    (4, "Chicken Biryani"),
    (5, "Chicken Dum Biryani"),
    (6, "Prawns Biryani"),
    (7, "Fish Birayani")
]).toDF(["food_id", "food_item"])

ratingDF = spark.sparkContext.parallelize([
    (1, 5),
    (2, 3),
    (3, 4),
    (4, 4),
    (5, 5),
    (6, 4),
    (7, 4)
]).toDF(["food_id", "rating"])

foodDF.show()
ratingDF.show()

#Full join foodDF and ratingDF
fulljoindf=foodDF.join(ratingDF,"full")
fulljoindf.show()



























