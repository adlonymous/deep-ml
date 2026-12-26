def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    scores = []
    for movie in movies:
        score = 0
        for i in range (0, len(movie)):
            score += taste[i]*movie[i]
        scores.append(score)
    return scores

