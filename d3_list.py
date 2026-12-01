movies = ["Jersey", "3", "SS", "PJ", "HiNanna"]

print(movies[0])
print(movies[-1])
print(len(movies))

movie_details = [
    {"title": "Jersey", "year": 2020},
    {"title": "3", "year": 2008},
    {"title": "SS", "year": 2023},
    {"title": "PJ", "year": 2004},
    {"title": "HiNanna", "year": 2022},
]

print(
    f"My favorite moive is {movie_details[3]['title']}, released in {movie_details[3]['year']}."
)

movie_details.append({"title": "STK", "year": 2010})
movies.append("Sitaramam")
print(movies)
print(len(movie_details))
