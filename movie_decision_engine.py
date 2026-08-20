# ======================================
# CREATE MOVIE COLLECTION
# ======================================

# A list to store the movie dictionaries.
movies = [{"Title": "The Notebook", "Genre": "Romance/ Drama", "Mood": "Emotional", "Ratings": 7.8, "Duration": "123 Minutes"},
          {"Title": "Titanic", "Genre": "Romance/Drama", "Mood": "Emotional/ Tragic", "Ratings": 8.0, "Duration": "194 minutes"},
          {"Title": "Avatar", "Genre": "Science Fiction/ Action/ Adventure", "Mood":"Adventurous", "Ratings":7.9, "Duration": "162 minutes"},
          {"Title": "John Wick", "Genre":"Action/ Crime/ Thriller", "Mood": "Intense", "Ratings":7.5, "Duration": "101 minutes"},
          {"Title":"Interstellar", "Genre": "Science Fiction / Adventure / Drama", "Mood": "Thought-provoking", "Ratings":8.7, "Duration": "169 minutes" }
          ]

# ======================================
# COLLECT USER PREFERENCES
# ======================================

genre = input("What genre are you looking for? (Drama, Romance, Science fiction, Adventure, Crime, Thriller): ").strip().title()
mood = input("What mood are you in? (Emotional, Tragic, Intense, Adventurous, Thought-provoking): ").strip().title()
rating = input("What is the minimum rating you're comfortable with?(1-10): ").strip()
duration = input("How much time do you have? (Under 2 Hours, 2-2.5 Hours, More than 2.5 Hours): ").strip().title()


