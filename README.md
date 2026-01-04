# Movie Recommendation System

This project implements an item-based collaborative filtering recommendation system that suggests movies to users based on similarity between movies. The system uses the MovieLens dataset and provides recommendations through a graphical user interface built with Tkinter.

## Project Overview
The recommendation system analyzes user ratings to identify relationships between movies. Using cosine similarity, it recommends movies that are similar to a selected movie. The application integrates data processing, machine learning techniques, and a graphical interface into a complete end-to-end system.

## Features
- Item-based collaborative filtering
- Cosine similarity for movie similarity calculation
- Real-world MovieLens dataset
- Graphical user interface using Tkinter
- Interactive movie selection and recommendations
- Clean and colorful UI design

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Tkinter
- CSV files (MovieLens dataset)
- Visual Studio Code

## Dataset
The project uses the MovieLens (latest-small) dataset:
- `movies.csv` – contains movie details such as title and genres
- `ratings.csv` – contains user ratings for movies

The `movieId` column is used as a key to link both datasets.

## How It Works
1. Load movie and rating data from CSV files.
2. Create a movie–user rating matrix.
3. Compute cosine similarity between movies.
4. Select a movie and identify similar movies.
5. Display recommended movies through a Tkinter GUI.


