import pandas as pd 
movies = pd.read_csv("movies.csv")
ratings = pd.read_csv("ratings.csv")
print("Movies Dataset:")
print(movies.head())
print("\nRatings Dataset:")
print(ratings.head())
print("\nMovies Info:")
print(movies.info())
print("\nRatings Info:")
print(ratings.info())

movie_user_matrix = ratings.pivot_table(
    index="movieId", columns="userId", values="rating"
)
movie_user_matrix.fillna(0, inplace=True)
print("\nMovie-User Rating Matrix:")
print(movie_user_matrix.head())
print("\nMatrix Shape:", movie_user_matrix.shape)

from sklearn.metrics.pairwise import cosine_similarity
movie_similarity = cosine_similarity(movie_user_matrix)
movie_similarity_df =pd.DataFrame(
    movie_similarity, index=movie_user_matrix.index, columns=movie_user_matrix.index
)
print("\nMovie Similarity Matrix:")
print(movie_similarity_df.head())

def recommend_movies(movie_title, top_n=5):
    movie_id = movies[movies["title"] == movie_title]["movieId"].values

    if len(movie_id) == 0:
        return ["Movie not found in database"]

    movie_id = movie_id[0]

    similarity_scores = movie_similarity_df[movie_id]
    similar_movies = similarity_scores.sort_values(ascending=False)
    similar_movies = similar_movies.drop(movie_id)
    top_movies = similar_movies.head(top_n).index
    recommended_titles = movies[movies["movieId"].isin(top_movies)]["title"].tolist()
    return recommended_titles

import tkinter as tk
from tkinter import ttk, messagebox
def show_recommendations():
    selected_movie = movie_combo.get()
    if selected_movie == "":
        messagebox.showwarning("Warning", "Please select a movie")
        return
    recommendations = recommend_movies(selected_movie, top_n=5)
    result_box.delete(0, tk.END)
    for movie in recommendations:
        result_box.insert(tk.END, movie)

window=tk.Tk()
window.title("Movie Recommendation System")
window.geometry("500x400")
window.config(bg="#F2F4F4")
title_label = tk.Label(
    window, text="Movie Recommendation System", font=("Arial", 16, "bold") , 
     bg="#F2F4F4", fg="#2C3E50"
)
title_label.pack(pady=10)
movie_label = tk.Label(window, text="Select a Movie:", bg="#F2F4F4",
    font=("Arial", 11))
movie_label.pack()
movie_combo = ttk.Combobox( window, width=50, values=sorted(movies["title"].tolist())
)
movie_combo.pack(pady=5)
recommend_button = tk.Button(
    window, text="Recommend Movies", font=("Arial", 12, "bold"),
      bg="#5DADE2", fg="white",  padx=10, command=show_recommendations
)
recommend_button.pack(pady=10)
result_label = tk.Label(window, text="Recommended Movies:", 
    bg="#F2F4F4", font=("Arial", 11, "bold")
)
result_label.pack()
result_box = tk.Listbox(window, width=60, height=8,
     bg="#EBF5FB", fg="#1B4F72", font=("Arial", 10)                    )
result_box.pack(pady=5)

window.mainloop()

