import pandas as pd  # Importing the pandas library to handle data

# Loading the dataset from the provided file path
Netflix_data = pd.read_csv("E:\\netflix_titles_nov_2019.csv")

# Filling missing values in the dataset with an empty string to avoid errors during processing
Netflix_data.fillna('', inplace=True)

# Function to get movie recommendations based on rating for a single movie
def get_rating_based_recommendations(title):
    # Getting the rating of the input movie
    movie_rating = Netflix_data.loc[Netflix_data['title'] == title, 'rating'].values[0]
    
    # Displaying the rating of the input movie
    print(f"Rating of '{title}': {movie_rating}")
    
    # Filtering the dataset to get movies with the same rating
    similar_movies = Netflix_data[Netflix_data['rating'] == movie_rating]
    
    # Excluding the input movie from the recommendations
    similar_movies = similar_movies[similar_movies['title'] != title]
    
    # Getting the top 10 most similar movies with the same rating
    recommended_titles = similar_movies[['title', 'rating']].head(10).values.tolist()  
    
    return movie_rating, recommended_titles  # Returning the movie's rating and recommended titles with ratings


print(Netflix_data["title"].head(10))



# Asking the user for a single movie title
movie_title = input("Enter a movie title: ")

# Getting recommendations for the provided movie title
movie_rating, recommended_movies = get_rating_based_recommendations(movie_title)

# Printing the recommendations
print(f"\nMovies similar to '{movie_title}' based on the same rating '{movie_rating}':")
for movie, rating in recommended_movies:
    print(f"- {movie} (Rating: {rating})")