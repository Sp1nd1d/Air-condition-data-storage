from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, IntegerType, StringType
from pyspark.sql.functions import min, mean, max, round

spark = SparkSession.builder.appName("AirPollutionAnalytics").getOrCreate()
sc = spark.sparkContext

schema = StructType([
    StructField("country", StringType(), True),
    StructField("city", StringType(), True),
    StructField("aqi_value", IntegerType(), True),
    StructField("aqi_category", StringType(), True),
    StructField("co_aqi_value", IntegerType(), True),
    StructField("co_aqi_category", StringType(), True),
    StructField("ozone_aqi_value", IntegerType(), True),
    StructField("ozone_aqi_category", StringType(), True),
    StructField("no2_aqi_value", IntegerType(), True),
    StructField("no2_aqi_category", StringType(), True),
    StructField("pm2_5_aqi_value", IntegerType(), True),
    StructField("pm2_5_aqi_category", StringType(), True)
])

df = spark.read.csv("hdfs://namenode:9000/projectwarehouse/air_pollution/part-m-*", header=False, sep="\t", schema=schema, nullValue="", mode="PERMISSIVE")

df_clean = df.dropna()

country_stats = df_clean.groupBy("country").agg(
    min("aqi_value").alias("min_aqi"),
    round(mean("aqi_value"), 2).alias("avg_aqi"),
    max("aqi_value").alias("max_aqi"),
    min("co_aqi_value").alias("min_co"),
    round(mean("co_aqi_value"), 2).alias("avg_co"),
    max("co_aqi_value").alias("max_co")
    min("ozone_aqi_value").alias("min_ozone"),
    round(mean("ozone_aqi_value"), 2).alias("avg_ozone"),
    max("ozone_aqi_value").alias("max_ozone")
    min("pm2_5_aqi_value").alias("min_pm2_5"),
    round(mean("pm2_5_aqi_value"), 2).alias("avg_pm2_5"),
    max("pm2_5_aqi_value").alias("max_pm2_5")
)

country_stats.coalesce(1).write.mode("overwrite").parquet("hdfs://namenode:9000/projectwarehouse/analytics")
spark.stop()

