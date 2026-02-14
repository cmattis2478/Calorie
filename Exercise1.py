import json

data = []

with open("imdb_movies_2000to2022.prolific.json", "r") as file:
    for line in file:
        data.append(json.loads(line))
print("loaded:", len(data))
print(type(data))

#top 10 actors 

actor_count = {}

for movie in data:
    actors = movie.get("actors", [])
    for actor in actors:
        actor_name = actor[1] #to get the true actor name instead of actor id
        actor_count[actor_name] = actor_count.get(actor_name, 0) + 1
top_actor = sorted(actor_count.items(), key=lambda x: x[1], reverse=True)[:10]

for actor, count in top_actor:
    print(actor, count)

#most freq genre
genre_count = {}

for movie in data: 
    genres = movie.get("genres", [])
    for genre in genres:
        genre_type = genre
        genre_count[genre_type] = genre_count.get(genre_type, 0) + 1
top_genre = sorted(genre_count.items(), key=lambda x: x[1], reverse=True)[:10]

for genre, count in top_genre:
    print(genre, count)

#highest rated films 

film_ratings= [
    movie for movie in data if "rating" in movie and "avg" in movie["rating"]
]

top_rated = sorted(
    film_ratings, key=lambda x: x["rating"]["avg"], reverse=True
)[:10]

for movie in top_rated:
    print(movie["title"], movie["rating"]["avg"])

#most votes 

film_votes = [
    movie for movie in data if "rating" in movie and "votes" in movie["rating"]
]
top_voted = sorted(
    film_votes, key=lambda x: x["rating"]["votes"], reverse=True
)[:10]

for movie in top_voted:
    print(movie["title"], movie["rating"]["votes"])
