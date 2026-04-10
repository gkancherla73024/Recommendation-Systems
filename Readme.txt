Movie Recommendation System Based on Rating

The project implements a simple content-based recommendation system using Python. The system recommends movies with the same rating as an input movie title. It is designed to help users discover movies that match the rating of the movie they are interested in.

Table of Contents
- Overview
- Getting Started
- Dependencies
- Usage
- Code Structure
- License

Overview

The recommendation system takes a movie title as input, retrieves its rating, and then recommends other movies that share the same rating. It uses the Netflix Titles dataset to fetch movie details such as title, rating, and genre. The system filters out the input movie from the recommendations and suggests up to 10 movies that share the same rating.

The project is implemented using Python and pandas for data manipulation.

Getting Started

To run this project locally, follow these steps:

1. Clone the repository to your local machine:
   git clone 

2. Navigate into the project directory:
   cd movie-recommendation-system

3. Ensure that you have the required dependencies installed. You can install them using pip:
   pip install -r requirements.txt

Dependencies

The following Python libraries are required to run this project:

- pandas: For data manipulation and filtering.
- Python 3.x: Make sure you're using Python 3 or higher.

To install the dependencies, use the following command:
pip install pandas numpy

Usage

1. Run the Python script to get movie recommendations based on the rating of an input movie:
   python Movie_recommendation.py

2. The program will prompt you to enter a movie title, for example:
   Enter a movie title: Chocolate

3. The system will return a list of movies with the same rating as the input title. The output will look something like:
   Rating of 'Chocolate': TV-14
   Movies similar to 'Chocolate' based on the same rating 'TV-14':
   - The Zoya Factor (Rating: TV-14)
   - Atlantics (Rating: TV-14)
   - Crazy people (Rating: TV-14)

Code Structure

The project contains the following key files:

- Movie_recommendation.py: The main script that implements the recommendation system logic.
- Netflix_titles.csv: The dataset containing Netflix movie titles, their ratings, and other relevant information.
- README.txt: A file that lists the Python dependencies for the project.

