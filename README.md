# 🎵 Music Recommender Simulation


# Video Demo:
https://youtu.be/Y3bXjcAKzUU

## Project Summary

This project is a small, explainable music recommender built from a CSV catalog. It uses a weighted scoring system to match songs to a user’s genre, mood, and energy preferences, then explains every recommendation in plain language. I updated it to include guardrails, logging, confidence scoring, and a built-in reliability check so the project satisfies the rubric’s testing and evaluation requirements.

## Why This Fits the AI Guidelines

The main feature is a **reliability/testing system** integrated into the app. The program now reports a confidence score for each recommendation list and runs a small evaluation suite against known sample profiles. That means the system does more than print static answers — it checks whether the top recommendation is behaving as expected and reports the result inside the app flow.

## Architecture Overview

The app follows this flow:

1. `data/songs.csv` stores the catalog.
2. `load_songs()` reads and validates the data.
3. `score_song()` compares each song against a user profile.
4. `recommend_songs()` ranks songs from best to worst.
5. `confidence_from_recommendations()` measures how clear the top choice is.
6. `evaluate_profiles()` checks the system against known sample cases.
7. `main.py` prints recommendations and the reliability report.

In short: data in → validation and scoring → ranked results → reliability summary out.

## How The Scoring Works

Each song includes these attributes: genre, mood, energy, tempo, valence, danceability, and acousticness. A user profile includes favorite genre, favorite mood, target energy, and an optional acoustic preference.

The current scoring rule is:

- Genre match: +2.0
- Mood match: +1.0
- Energy similarity: up to +1.0
- Danceability bonus: +0.3 when danceability is above 0.7
- Optional acoustic preference bonus: +0.4 for acoustic matches when the flag is enabled

The system returns the top recommendations with explanations so you can see exactly why each song was chosen.

## Setup Instructions

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the project

```bash
cd src
python main.py
```

To demo custom inputs live from the terminal:

```bash
cd src
python main.py --interactive
```

### 3. Run the tests

```bash
pytest
```

## Sample Interactions

### Example 1: High-Energy Pop

Input profile:

- genre: pop
- mood: happy
- energy: 0.8

Expected result:

- The system should rank Sunrise City near the top.
- The confidence score should be relatively high because the winner is clearly separated from the runner-up.

### Example 2: Chill Lofi

Input profile:

- genre: lofi
- mood: chill
- energy: 0.4

Expected result:

- The system should favor Night Shift Notes, Quiet Lantern, and Midnight Coding.
- The explanations should mention genre, mood, and energy closeness.

### Example 3: Deep Intense Rock

Input profile:

- genre: rock
- mood: intense
- energy: 0.9

Expected result:

- Thunder Chapel should be the top result.
- The reliability report should mark this profile as a pass.

## Design Decisions

- I kept the recommender rule-based instead of using a machine learning model because the dataset is tiny and the goal is explainability.
- I added logging and input validation so bad values do not crash the app.
- I kept the scoring deterministic so the output is reproducible and easy to test.
- I added confidence and evaluation reporting because the rubric asks for measurable reliability, not just a demo.

## Testing Summary

The test suite covers:

- ranking order for a small catalog
- explanation generation
- input normalization and energy clamping
- confidence scoring
- evaluation reporting
- acoustic preference handling

The reliability report in `main.py` also checks the sample profiles against expected top picks.

## Limitations

- The catalog is small, so results are limited by the songs available.
- The recommender still uses simple feature matching, not collaborative filtering.
- The system does not learn from user feedback over time.

## Reflection

See [reflection.md](reflection.md) for the full reflection on what I learned, what worked, and where the system can still fail.

## Model Card

See [model_card.md](model_card.md) for the full model card, including intended use, evaluation, and limitations.
