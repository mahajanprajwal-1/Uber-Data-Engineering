from typing import List
from pyspark.sql import DataFrame
from pyspark.sql.functions import *
from pyspark.sql.window import Window
class transformations:

    def dedup(self, df,dedup_cols:List,cdc:str):
         
        df=df.withColumn("dedupkey",concat(*dedup_cols))
        df=df.withColumn("dedupCounts",row_number().over(Window.partitionBy("dedupkey").orderBy(cdc)))
        df = df.drop("dedup","dedupCounts")
        return df
        
        

        