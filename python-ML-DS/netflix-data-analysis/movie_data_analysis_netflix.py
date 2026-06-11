# What is the most frequent genre of movies released on Netflix?
# Which has highest votes in vote avg column?
# What movie got the highest popularity? what's its genre?
# What movie got the lowest popularity? what's its genre?
# Which year has the most filmmed movies?

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("data/mymoviedb.csv", lineterminator="\n")

df.head()

df.info()

df["Genre"].head()

df.duplicated().sum() # To check for any duplicate

df.describe()

# • Exploration Summary
# • we have a dataframe consisting of 9827 rows and 9 columns.
# • our dataset looks a bit tidy with no NaNs nor duplicated values.
# • Release_Date column needs to be casted into date time and to extract only the year value 
# • Overview, Original_Languege and Poster-Url wouldn't be so useful during analysis, So we will drop them
# • there is noticable outliers in Popularity column
# • Vote_Average bettter be categorised for proper analysis.
# • Genre column has comma saperated values and white spaces that needs to be handled and casted into categories

# # Data Cleaning

# casting column a
df['Release_Date'] = pd.to_datetime(df['Release_Date'])
print(df['Release_Date'].dtypes)

# To get only year from date time
df['Release_Date'] = df['Release_Date'].dt.year
df['Release_Date'].dtypes

df.head()

# Dropping Overview, Original_Languege and Poster-Url
# making list of column to be dropped
cols = ['Overview', 'Original_Language', 'Poster_Url']
# dropping columns and confirming changes
df.drop(cols, axis = 1, inplace = True)
df.columns

# categorizing Vote_Average column
# We would cut the Vote_Average values and make 4 categories: popular, average
# below_avg, not_popular to describe it more using catigorize_col() function
# provided above

def categorize_col (df, col, labels):
    
    # setting the edges to cut the column accordingly
    edges = [df[col].describe()['min'],
             df[col].describe()['25%'],
             df[col].describe()['50%'],
             df[col].describe()['75%'],
             df[col].describe()['max']]
    
    df[col] = pd.cut(df[col], edges, labels = labels, duplicates='drop')
    return df

#  define labels for edges
labels = ['not_popular', 'below_avg', 'average', 'popular']
# categorize column based on labels and edges
categorize_col(df, 'Vote_Average', labels)
# confirming changes
df['Vote_Average'].unique()

df.head()

# exploring column
df['Vote_Average'].value_counts()

# dropping NaNs
df.dropna(inplace = True)
# confirming
df.isna().sum()

# we'd split genres into a list and then explode our dataframe to have only one genre per row for ezch movie

# split the strings into lists
df['Genre'] = df['Genre'].str.split(', ')
# explode the lists
df = df.explode('Genre').reset_index(drop=True)
df.head()

# casting column into category
df['Genre'] = df['Genre'].astype('category')
# confirming changes
df['Genre'].dtypes

df.nunique()

df.head()

## Data Visualization

# setting up seaborn configurations
sns.set_style('whitegrid') 

# Q1: What is the most frequent genre in the dataset?
# showing stats. on genre column
df['Genre'].describe()

# visualizing genre column
sns.catplot(y = 'Genre', data = df, kind = 'count', 
            order = df['Genre'].value_counts().index,
            color = '#4287f5')
plt.title('genre column distribution')
plt.show()

# Q2: What genres has highest votes ?
# visualizing vote_average column
sns.catplot(y = 'Vote_Average', data = df, kind = 'count', 
            order = df['Vote_Average'].value_counts().index,
            color = '#4287f5')
plt.title('votes destribution')
plt.show()

# Q3: What movie got the highest popularity ? what's its  genre? 
# checking max popularity in dataset
df[df['Popularity'] == df['Popularity'].max()]

# Q4: What movie got the lowest popularity? what's its genre?
# checking max popularity in dataset
df[df['Popularity'] == df['Popularity'].min()]

# Q5: Which year has the most filmmed movies?
df['Release_Date'].hist()
plt.title('Release_Date column distribution')
plt.show()