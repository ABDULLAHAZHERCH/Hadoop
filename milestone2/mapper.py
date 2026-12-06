#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split(',')
    if len(parts) < 3:
        continue
    movie_id = parts[1].strip()
    rating_str = parts[2].strip()
    try:
        rating = float(rating_str)
        print(f"{movie_id}\t{rating}")
    except ValueError:
        # Skips header row (e.g., "userId,movieId,rating,timestamp") or invalid entries
        continue
