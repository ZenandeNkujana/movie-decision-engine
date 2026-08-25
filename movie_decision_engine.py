# ======================================
# CREATE MOVIE COLLECTION
# ======================================

# A list to store the movie dictionaries.
movies = [{"Title": "The Notebook", "Genre": "Romance/ Drama", "Mood": "Emotional", "Ratings": 7.8, "Duration": 123},#duration is in minutes
          {"Title": "Titanic", "Genre": "Romance/Drama", "Mood": "Emotional/ Tragic", "Ratings": 8.0, "Duration": 194},
          {"Title": "Avatar", "Genre": "Science Fiction/ Action/ Adventure", "Mood":"Adventurous", "Ratings":7.9, "Duration": 162 },
          {"Title": "John Wick", "Genre":"Action/ Crime/ Thriller", "Mood": "Intense", "Ratings":7.5, "Duration": 101},
          {"Title":"Interstellar", "Genre": "Science Fiction / Adventure / Drama", "Mood": "Thought-provoking", "Ratings":8.7, "Duration": 169 }
          ]

# ======================================
# COLLECT USER PREFERENCES
# ======================================

genre = input("What genre are you looking for? (Drama, Romance, Science fiction, Adventure, Crime, Thriller): ").strip().title()
mood = input("What mood are you in? (Emotional, Tragic, Intense, Adventurous, Thought-provoking): ").strip().title()
rating = input("What is the minimum rating you're comfortable with?(1-10): ").strip()
available_time = input("How much time do you have? (Under 2 Hours, 2-2.5 Hours, More than 2.5 Hours): ").strip().title()

# ======================================
# PREPARE USER PREFERENCES
# ======================================
#duration conversions into minutes

def duration_conversion(available_time):
    if available_time == "Under 2 Hours":
        return 120
    elif available_time== "2-2.5 Hours":
        return 150
    elif available_time == "More Than 2.5 Hours":
        return 151
print(duration_conversion("Under 2 Hours"))


# ======================================
# COMPARE MOVIES WITH USER PREFERENCES
# ======================================
# Decision making
# Duration

# Compare each movie's duration with the user's available time.
def movie_duration(available_time):
    matching_movies = []

    for movie in movies:
        if movie["Duration"] <= available_time:
            matching_movies.append(movie)

    return matching_movies

# Convert the user's duration choice into minutes.
available_time = duration_conversion(available_time)

# Find the movies that match the user's available time.
returned_movies = movie_duration(available_time)

# Display the matching movies.
print(returned_movies)


# Mood
def movie_mood(mood, movies_to_check):
    matching_movies = []
    for movie in movies_to_check:
        if movie["Mood"] == mood:
            matching_movies.append(movie)
    return matching_movies

returned_movies = movie_mood(mood, returned_movies)


# Genre
def movie_genre(genre, movies_to_check):
    matching_movies = []

    for movie in movies_to_check:
        if genre in movie["Genre"]:
            matching_movies.append(movie)

    return matching_movies

returned_movies = movie_genre(genre, returned_movies)


#Rating