from pyspark.sql import SparkSession

# Inicializando Spark
spark = SparkSession.builder.appName("ExemploPySpark").getOrCreate()

# Criando DataFrame distribuído
dados = [("João", 100), ("Maria", 200), ("Ana", 150)]
df = spark.createDataFrame(dados, ["nome", "valor"])

print("Dados agregados por nome:")
df.groupBy("nome").sum("valor").show()
