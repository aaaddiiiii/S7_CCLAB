import socket
import threading
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, udf
from pyspark.sql.types import BooleanType

HOST = '127.0.0.1'
PORT = 65432

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((HOST, PORT))
s.listen()

spark = SparkSession.builder.appName("PalindromeServer").getOrCreate()


def is_palindrome(word):
    return word.lower() == word.lower()[::-1]


pal_udf = udf(is_palindrome, BooleanType())


def handle_client(c):
    data = c.recv(1024).decode()
    words = [w.strip() for w in data.split()]
    df = spark.createDataFrame([(w,) for w in words], ["word"])
    df = df.filter(pal_udf(col("word")))
    result = [row.word for row in df.collect()]
    c.send(" ".join(result).encode())
    c.close()


while True:
    conn, addr = s.accept()
    threading.Thread(target=handle_client, args=(conn,), daemon=True).start()
