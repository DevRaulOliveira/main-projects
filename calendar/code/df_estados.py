import requests
from pyspark.sql import functions as F

url = "https://servicodados.ibge.gov.br/api/v1/localidades/estados"

response = requests.get(url, timeout=30)
response.raise_for_status()

estados = response.json()

df_raw = spark.createDataFrame(estados)

df_estados = (
    df_raw.select(
        F.col("id").cast("int").alias("id_estado"),
        F.col("sigla").cast("string").alias("sigla_uf"),
        F.col("nome").cast("string").alias("nome_estado"),
        F.col("regiao.id").cast("int").alias("id_regiao"),
        F.col("regiao.sigla").cast("string").alias("sigla_regiao"),
        F.col("regiao.nome").cast("string").alias("nome_regiao"),
    ).withColumn("ingested_at", F.current_timestamp())
)

df_estados.write.mode("overwrite").format("delta").saveAsTable("workspace.calendar.ibge_estados")
