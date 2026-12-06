#!/usr/bin/env python3
import sys
import json
import re

def load_words(filepath):
    words = set()
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            w = line.strip().lower()
            if w and not w.startswith(';'):
                words.add(w)
    return words

pos_words = load_words('positive_words.txt')
neg_words = load_words('negative_words.txt')
stop_words = load_words('stop_words.txt')

TOKEN_RE = re.compile(r"[a-zA-Z']+")

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    try:
        tweet = json.loads(line)
    except json.JSONDecodeError:
        continue

    if not isinstance(tweet, dict):
        continue

    raw_text = tweet.get('social_feed')
    if raw_text is None:
        raw_text = tweet.get('full_text')
    if raw_text is None:
        raw_text = tweet.get('text')
    text = str(raw_text) if raw_text is not None else ''

    tokens = TOKEN_RE.findall(text.lower())

    p_i = 0
    n_i = 0
    for tok in tokens:
        if tok in stop_words:
            continue
        if tok in pos_words:
            p_i += 1
        if tok in neg_words:
            n_i += 1

    s_i = (p_i - n_i) / (p_i + n_i + 1)

    if s_i > 0:
        label = "positive"
    elif s_i < 0:
        label = "negative"
    else:
        label = "neutral"

    tweet["sentiment"] = label
    print(f"{label}\t{json.dumps(tweet, ensure_ascii=False)}")
