#s-1 import the libraries
import pandas as pd 
import matplotlib.pyplot as plt

# load the daatase')
df = pd.read_csv('netflix_data.csv')

# clean the data
df.dropna(subset=["type","title","director","cast","country","date_added","release_year","rating","duration",])
types_count = df['type'].value_counts()
plt.figure(figsize=(6,4))
plt.bar(types_count.index, types_count.values, color=['skyblue', 'salmon'])
plt.title('Number of Movies Vs Shows on Netflix')
plt.xlabel('Type')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('movies_vs_tvshows.png')
plt.show()

rating_count = df['rating'].value_counts()
plt.figure(figsize=(8,6))
plt.pie(rating_count.values, labels=rating_count.index, autopct='%1.1f%%', startangle=90)
plt.title('percentage of content rating')
plt.tight_layout()
plt.savefig('content_rating.png')
plt.show()

movies_df = df[df['type'] == 'Movie']
movies_df['duration'] = movies_df['duration'].str.replace(' min', '').astype(int)
plt.figure(figsize=(8,6))
plt.hist(movies_df['duration'], bins=20, color='lightgreen', edgecolor='black')
plt.title('Distribution of Movie Durations on Netflix')
plt.xlabel('Duration (minutes)')    
plt.ylabel('Number of Movies')
plt.tight_layout()
plt.savefig('movie_durations.png')
plt.show()

release_year_count = df['release_year'].value_counts().sort_index()
plt.figure(figsize=(10,6))
plt.scatter(release_year_count.index, release_year_count.values, color='purple')
plt.title('Number of Releases per Year on Netflix')
plt.xlabel('Release Year')  
plt.ylabel('Number of shows')
plt.tight_layout()
plt.savefig('releases_year_scatter.png')
plt.show()

country_count = df['country'].value_counts().head(10)
plt.figure(figsize=(10,6))
plt.barh(country_count.index, country_count.values, color='orange')
plt.title('Top 10 Countries by Number of Netflix Titles')
plt.xlabel('Number of Titles')
plt.ylabel('Country')
plt.tight_layout()
plt.savefig('top_countries_netflix.png')
plt.show()


content_by_year = df.groupby(['release_year', 'Type']).size().unstack().fillna(0)

fig,ax = plt.subplots(figsize=(12,6))

#first subplot for movies

ax[0].plot(content_by_year.index, content_by_year['Movie'], color='blue')
ax[0].set_title(' Movies Released per Years')
ax[0].set_xlabel('Release Year')
ax[0].set_ylabel('Number of Movies')

#second subplot for tv shows

ax[0].plot(content_by_year.index, content_by_year['Tv show'], color='red')
ax[0].set_title(' Tv show Released per Years')
ax[0].set_xlabel('Release Year')
ax[0].set_ylabel('Number of Movies')

fig.suptitle('Comparison of Movies and TV Shows Released per Year')

plt.tight_layout()
plt.savefig('movies_tvshows_comparison.png')
plt.show()
