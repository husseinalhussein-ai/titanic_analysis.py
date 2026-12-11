import numpy as np
import pandas as pd
file_path = "/storage/emulated/0/Download/titanic.csv"
df =pd.read_csv(file_path)
df.info()
df=df.drop("Cabin",axis=1)
df["Age"]=df["Age"].fillna(df["Age"].mean())
df["Embarked"]=df["Embarked"].fillna(df["Embarked"].mode()[0])
df["Sex"]=df["Sex"].map({"male":0,"female":1})
df["FamilySize"]=df["SibSp"]+df["Parch"]+1
print(df)
print(df.groupby("Sex")["Survived"].mean())
print(df.groupby("Pclass")["Survived"].mean())
print(df.groupby("FamilySize")["Survived"].mean())
df1=df.groupby("Embarked")["Age"].mean()
sort_value1=df1.sort_values()
print(sort_value1)
