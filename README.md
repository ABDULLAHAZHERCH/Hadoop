# Hadoop MapReduce: Movie Ratings & Tweet Sentiment Analysis

DS 584: Cloud Computing (Fall 2026) — Apache Hadoop pseudo-distributed MapReduce pipelines implemented in Python using Hadoop Streaming.

## Structure
- `milestone2/` — Average movie rating calculation (`mapper.py`, `reducer.py`, `movie_avg_ratings.txt`)
- `milestone3/` — JSON tweet sentiment classification (`mapper.py`, `reducer.py`) using $s_i = \frac{p_i - n_i}{p_i + n_i + 1}$
