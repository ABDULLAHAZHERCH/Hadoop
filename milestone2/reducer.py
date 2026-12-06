#!/usr/bin/env python3
import sys

current_movie = None
rating_sum = 0.0
rating_count = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    try:
        movie_id, rating_str = line.split('\t', 1)
        rating = float(rating_str)
    except ValueError:
        continue

    if current_movie == movie_id:
        rating_sum += rating
        rating_count += 1
    else:
        if current_movie is not None and rating_count > 0:
            avg_rating = rating_sum / rating_count
            print(f"{current_movie}\t{avg_rating:.4f}")
        current_movie = movie_id
        rating_sum = rating
        rating_count = 1

# Output the last movie
if current_movie is not None and rating_count > 0:
    avg_rating = rating_sum / rating_count
    print(f"{current_movie}\t{avg_rating:.4f}")
