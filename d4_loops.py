movie_details = [
    {"title": "Jersey", "year": 2020},
    {"title": "3", "year": 2008},
    {"title": "SS", "year": 2023},
    {"title": "PJ", "year": 2004},
    {"title": "HiNanna", "year": 2022},
]

for movie in movie_details:
    print(f"{movie['title']} ({movie['year']})")

for movie in movie_details:
    if movie["year"] > 2015:
        print(f"{movie['title']}")

for movie in movie_details:
    if movie["year"] > 2015:
        print(f"{movie['title']} ({movie['year']}) - new.")
    else:
        print(f"{movie['title']}({movie['year']}) - classic.")
