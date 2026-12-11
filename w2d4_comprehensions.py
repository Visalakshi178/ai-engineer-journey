movie_details = [
    {"title": "Jersey", "year": 2020},
    {"title": "3", "year": 2008},
    {"title": "SS", "year": 2023},
    {"title": "PJ", "year": 2004},
    {"title": "HiNanna", "year": 2022},
]


titles = [movie["title"] for movie in movie_details]

new_titles = [movie["title"] for movie in movie_details if movie["year"] > 2015]

movie_titles = [f"{movie['title']} ({movie['year']})" for movie in movie_details]

oldest_first = sorted(movie_details, key=lambda movie: movie["year"], reverse=False)

newest_first = sorted(movie_details, key=lambda movie: movie["year"], reverse=True)

alph_order = sorted(movie_details, key=lambda movie: movie["title"], reverse=False)

print(titles)
print(new_titles)
print(movie_titles)
print(oldest_first)
print(newest_first)
print(alph_order)
