from pyspark.sql import SparkSession
from pyspark.sql.functions import explode, split, col, lower

# Initialize SparkSession
spark = SparkSession.builder \
    .appName("WordCount_CaseInsensitive") \
    .getOrCreate()

# Read the text file into a DataFrame
text_df = spark.read.text("file.txt")

# Split each line into words, explode into rows, and convert to lowercase
words_df = text_df.select(
    explode(split(col("value"), r"\W+")).alias("word")
).withColumn("word", lower(col("word")))

# Filter out empty strings
words_df = words_df.filter(words_df.word != "")

# Group by word and count
word_counts = words_df.groupBy("word").count()

# Show results
word_counts.show(truncate=False)

# Stop SparkSession
spark.stop()
