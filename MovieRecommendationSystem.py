import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns
import statistics as s
column_names = ['user_id','item_id','rating','timestamp']
df = pd.read_csv('krishna.csv')
df.head()
movie_titles=pd.read_csv('Jaggannath.csv')
movie_titles.head()
df1 = pd.merge(df,movie_titles)
df1.head()



df1.head()
df2=pd.merge(df1,movie_titles,on='movieId')
df2.head()


2
ratings = pd.DataFrame()
ratings.head()
df2.head()
df2.groupby(['title_x'])['rating'].sum()
df2.groupby(['title_x'])['rating'].count().sort_values(ascending=False).head()
wow=pd.DataFrame(df2.groupby('title_x')['rating']).mean()
wow.head()
krishna=pd.DataFrame(df2.groupby('title_x')['rating'].count())
krishna.head()
moviemat=df2.pivot_table(index='movieId',columns='title_x',values='rating')
moviemat.head()

roundmidnight=moviemat['title_x']
s=moviemat.corrwith(roundmidnight)





