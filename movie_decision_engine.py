# ======================================
# CREATE MOVIE COLLECTION
# ======================================

# A list to store the movie dictionaries.
movies = [{"title": "The Notebook", "genre": "Romance/ Drama", "mood": "Emotional", "rating": 7.8, "duration": 123},#duration is in minutes
          {"title": "Titanic", "genre": "Romance/Drama", "mood": "Emotional/ Tragic", "rating": 8.0, "duration": 194},
          {"title": "Avatar", "genre": "Science Fiction/ Action/ Adventure", "mood":"Adventurous", "rating":7.9, "duration": 162 },
          {"title": "John Wick", "genre":"Action/ Crime/ Thriller", "mood": "Intense", "rating":7.5, "duration": 101},
          {"title":"Interstellar", "genre": "Science Fiction / Adventure / Drama", "mood": "Thought-provoking", "rating":8.7, "duration": 169 }
          ]

# ======================================
# COLLECT USER PREFERENCES
# ======================================

genre = input("What genre are you looking for? (Drama, Romance, Science fiction, Adventure, Crime, Thriller): ").strip().title()
mood = input("What mood are you in? (Emotional, Tragic, Intense, Adventurous, Thought-provoking): ").strip().title()
rating = float(input("What is the minimum rating you're comfortable with? (1-10): ").strip())
available_time = input("How much time do you have? (Under 2 Hours, 2-2.5 Hours, More than 2.5 Hours): ").strip().title()


# ======================================
# COMPARE MOVIES WITH USER PREFERENCES
# ======================================
# Decision making
# Duration

# Compare each movie's duration with the user's available time.
def movie_duration(available_time):
    matching_movies = []

    for movie in movies:
        if available_time == "Under 2 Hours":
            if movie["duration"] < 120:
                matching_movies.append(movie)

        elif available_time == "2-2.5 Hours":
            if 120 <= movie["duration"] <= 150:
                matching_movies.append(movie)

        elif available_time == "More Than 2.5 Hours":
            if movie["duration"] > 150:
                matching_movies.append(movie)

    return matching_movies

# Find the movies that match the user's available time.
returned_movies = movie_duration(available_time)

# Display the matching movies.
print(returned_movies)


# Mood
def movie_mood(mood, movies_to_check):
    matching_movies = []
    for movie in movies_to_check:
        if mood in movie["mood"]:
            matching_movies.append(movie)
    return matching_movies

returned_movies = movie_mood(mood, returned_movies)


# Genre
def movie_genre(genre, movies_to_check):
    matching_movies = []

    for movie in movies_to_check:
        if genre in movie["genre"]:
            matching_movies.append(movie)

    return matching_movies

returned_movies = movie_genre(genre, returned_movies)

    
#Rating
def rating_movies(rating, movies_to_check):
    matching_movies = []
    for movie in movies_to_check:
        if movie["rating"] >= rating:
            matching_movies.append(movie)
    return matching_movies
returned_movies = rating_movies(rating, returned_movies)
print(returned_movies)


            
# ======================================
# HANDLE FINAL RECOMMENDATION
# ====================================== 

if returned_movies:
    print("Here are your matching movies:")
    print(returned_movies)
    print("I hope you find something you enjoy!")
else:
    print("Unfortunately, we could not find a movie that matches your preferences.")