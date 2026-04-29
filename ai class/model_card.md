# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name

Music Recommender Simulation

## 2. Intended Use

This project is an educational, rule-based music recommender for a small song catalog. It is designed to demonstrate how feature-based ranking, explanation generation, and reliability checks can work together in an AI-style application.

It is intended for:

- classroom demonstrations
- debugging and testing exercises
- portfolio documentation

It is not intended for production music recommendation or for making decisions about people.

## 3. System Behavior

The recommender ranks songs by comparing each track against a user profile.

Scoring rules:

- matching genre: +2.0
- matching mood: +1.0
- energy similarity: up to +1.0
- danceability bonus: +0.3 when danceability is above 0.7
- optional acoustic preference bonus: +0.4 when the user explicitly asks for acoustic matches

The system returns the top ranked songs and a natural-language explanation for each result. It also computes a confidence score based on the gap between the top two candidates.

## 4. Data

The catalog is stored in [data/songs.csv](data/songs.csv) and contains 18 songs.

Strengths of the data:

- enough variety to test different moods and energy levels
- includes several genres beyond the starter set
- supports transparent feature-based scoring

Limitations of the data:

- the catalog is small
- some genres appear only once
- the data reflects a narrow slice of music styles
- there is no real listener feedback or behavioral history

## 5. Evaluation

I added a reliability check directly into the app. The system compares three sample profiles against expected top songs:

- High-Energy Pop → Sunrise City
- Chill Lofi → Midnight Coding
- Deep Intense Rock → Storm Runner

The app reports whether each case passes and shows the average confidence score.

The automated tests also check:

- ranking behavior
- user input normalization
- confidence scoring
- evaluation output
- acoustic preference handling

## 6. Strengths

- Transparent: every recommendation includes a reason string.
- Deterministic: the same input always produces the same output.
- Easy to test: the scoring rules are simple and measurable.
- Guardrailed: invalid energy values are clamped before scoring.

## 7. Limitations

- The model does not learn from user feedback.
- It does not use collaborative filtering.
- It assumes a small set of simple preferences.
- It can still over-prioritize genre, which may create a filter bubble.
- It cannot understand lyrics, context, or personal taste history.

## 8. Ethical Considerations

Because this is a simple recommender, the main risk is not harmful content but narrow representation. If the catalog is biased toward a few genres, the system will reflect that bias.

Potential misuse:

- treating the output as objective truth
- over-trusting the ranking without considering missing data
- assuming the system represents all user tastes fairly

Mitigations:

- clear explanations
- reliability checks
- input validation
- logging for debugging and review

## 9. Future Work

If this project were expanded, I would add:

- multi-genre preferences
- user feedback loops
- diversity-aware ranking
- richer metadata such as tempo and valence matching
- a larger catalog for better evaluation

## 10. Summary

This project shows how a simple recommendation system can still include many of the features expected in a responsible AI project: explanation, testing, evaluation, and guardrails. It is intentionally small, but it demonstrates the full pipeline from data loading to reliability reporting.
