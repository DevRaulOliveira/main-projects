import requests
from pyspark.sql import functions as F
from pyspark.sql import types as T

url = "https://servicodados.ibge.gov.br/api/v1/localidades/municipios"

response = requests.get(url, timeout=30)
response.raise_for_status()

municipios = response.json()

if not isinstance(municipios, list) or len(municipios) < 5000:
    raise ValueError(f"Retorno inesperado da API: {len(municipios) if isinstance(municipios, list) else type(municipios)} registros.")

regiao_schema = T.StructType([
    T.StructField("id", T.LongType(), True),
    T.StructField("sigla", T.StringType(), True),
    T.StructField("nome", T.StringType(), True),
])

uf_schema = T.StructType([
    T.StructField("id", T.LongType(), True),
    T.StructField("sigla", T.StringType(), True),
    T.StructField("nome", T.StringType(), True),
    T.StructField("regiao", regiao_schema, True),
])

mesorregiao_schema = T.StructType([
    T.StructField("id", T.LongType(), True),
    T.StructField("nome", T.StringType(), True),
    T.StructField("UF", uf_schema, True),
])

microrregiao_schema = T.StructType([
    T.StructField("id", T.LongType(), True),
    T.StructField("nome", T.StringType(), True),
    T.StructField("mesorregiao", mesorregiao_schema, True),
])

regiao_intermediaria_schema = T.StructType([
    T.StructField("id", T.LongType(), True),
    T.StructField("sigla", T.StringType(), True),
    T.StructField("nome", T.StringType(), True),
    T.StructField("UF", uf_schema, True),
])

regiao_imediata_schema = T.StructType([
    T.StructField("id", T.LongType(), True),
    T.StructField("nome", T.StringType(), True),
    T.StructField("regiao-intermediaria", regiao_intermediaria_schema, True),
])

municipio_schema = T.StructType([
    T.StructField("id", T.LongType(), True),
    T.StructField("nome", T.StringType(), True),
    T.StructField("microrregiao", microrregiao_schema, True),
    T.StructField("regiao-imediata", regiao_imediata_schema, True),
])

df_raw = spark.createDataFrame(municipios, schema=municipio_schema)

uf_col = F.coalesce(
    F.col("microrregiao.mesorregiao.UF"),
    F.col("`regiao-imediata`.`regiao-intermediaria`.UF")
)

regiao_col = F.coalesce(
    F.col("microrregiao.mesorregiao.UF.regiao"),
    F.col("`regiao-imediata`.`regiao-intermediaria`.UF.regiao")
)

df_municipios = (
    df_raw.select(
        F.col("id").cast("int").alias("id_municipio"),
        F.col("nome").cast("string").alias("nome_municipio"),
        F.col("microrregiao.id").cast("int").alias("id_microrregiao"),
        F.col("microrregiao.nome").cast("string").alias("nome_microrregiao"),
        F.col("microrregiao.mesorregiao.id").cast("int").alias("id_mesorregiao"),
        F.col("microrregiao.mesorregiao.nome").cast("string").alias("nome_mesorregiao"),
        uf_col.getField("id").cast("int").alias("id_estado"),
        uf_col.getField("sigla").cast("string").alias("sigla_uf"),
        uf_col.getField("nome").cast("string").alias("nome_estado"),
        regiao_col.getField("id").cast("int").alias("id_regiao"),
        regiao_col.getField("sigla").cast("string").alias("sigla_regiao"),
        regiao_col.getField("nome").cast("string").alias("nome_regiao"),
        F.col("`regiao-imediata`.id").cast("int").alias("id_regiao_imediata"),
        F.col("`regiao-imediata`.nome").cast("string").alias("nome_regiao_imediata"),
        F.col("`regiao-imediata`.`regiao-intermediaria`.id").cast("int").alias("id_regiao_intermediaria"),
        F.col("`regiao-imediata`.`regiao-intermediaria`.nome").cast("string").alias("nome_regiao_intermediaria"),
    ).withColumn("ingested_at", F.current_timestamp())
)

df_municipios.write.mode("overwrite").format("delta").saveAsTable("workspace.default.ibge_municipios")
