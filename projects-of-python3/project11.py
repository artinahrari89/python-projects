movies = ['dark' , 'friends' , 'interstellar' , 'joker']
genres = ['SciFi' , 'comedy' , 'SciFi' , 'drama']
watched = ['dark' , 'joker']
favorite_genre = "SciFi"
recommend = []
for i in range(len(movies)):
    if genres[i] == favorite_genre and movies[i] not in watched:
        recommend.append(movies[i])
print('suggested movies:' , recommend)