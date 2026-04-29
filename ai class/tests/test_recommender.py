from src.recommender import (
    Recommender,
    Song,
    UserProfile,
    confidence_from_recommendations,
    evaluate_profiles,
    score_song,
    validate_user_prefs,
)

def make_small_recommender() -> Recommender:
    songs = [
        Song(
            id=1,
            title="Test Pop Track",
            artist="Test Artist",
            genre="pop",
            mood="happy",
            energy=0.8,
            tempo_bpm=120,
            valence=0.9,
            danceability=0.8,
            acousticness=0.2,
        ),
        Song(
            id=2,
            title="Chill Lofi Loop",
            artist="Test Artist",
            genre="lofi",
            mood="chill",
            energy=0.4,
            tempo_bpm=80,
            valence=0.6,
            danceability=0.5,
            acousticness=0.9,
        ),
    ]
    return Recommender(songs)


def test_recommend_returns_songs_sorted_by_score():
    user = UserProfile(
        favorite_genre="pop",
        favorite_mood="happy",
        target_energy=0.8,
        likes_acoustic=False,
    )
    rec = make_small_recommender()
    results = rec.recommend(user, k=2)

    assert len(results) == 2
    # Starter expectation: the pop, happy, high energy song should score higher
    assert results[0].genre == "pop"
    assert results[0].mood == "happy"


def test_explain_recommendation_returns_non_empty_string():
    user = UserProfile(
        favorite_genre="pop",
        favorite_mood="happy",
        target_energy=0.8,
        likes_acoustic=False,
    )
    rec = make_small_recommender()
    song = rec.songs[0]

    explanation = rec.explain_recommendation(user, song)
    assert isinstance(explanation, str)
    assert explanation.strip() != ""


def test_validate_user_prefs_clamps_energy_and_normalizes_text():
    validated = validate_user_prefs({"genre": " Pop ", "mood": " HAPPY ", "energy": 1.7})

    assert validated["genre"] == "pop"
    assert validated["mood"] == "happy"
    assert validated["energy"] == 1.0


def test_confidence_from_recommendations_uses_score_gap():
    recommendations = [
        ({"title": "A"}, 4.2, "top pick"),
        ({"title": "B"}, 3.4, "runner-up"),
    ]

    confidence = confidence_from_recommendations(recommendations)

    assert confidence == round(min(1.0, (4.2 - 3.4) / 1.5), 2)


def test_evaluate_profiles_reports_expected_top_song():
    songs = [
        {
            "id": 1,
            "title": "Test Pop Track",
            "artist": "Test Artist",
            "genre": "pop",
            "mood": "happy",
            "energy": 0.8,
            "tempo_bpm": 120,
            "valence": 0.9,
            "danceability": 0.8,
            "acousticness": 0.2,
        },
        {
            "id": 2,
            "title": "Chill Lofi Loop",
            "artist": "Test Artist",
            "genre": "lofi",
            "mood": "chill",
            "energy": 0.4,
            "tempo_bpm": 80,
            "valence": 0.6,
            "danceability": 0.5,
            "acousticness": 0.9,
        },
    ]

    report = evaluate_profiles(
        {
            "Pop": {
                "genre": "pop",
                "mood": "happy",
                "energy": 0.8,
                "expected_top": "Test Pop Track",
            }
        },
        songs,
    )

    assert report["evaluated"] == 1
    assert report["matched"] == 1
    assert report["details"][0]["passed"] is True


def test_score_song_accepts_acoustic_preference_flag():
    user = {"genre": "pop", "mood": "happy", "energy": 0.8, "likes_acoustic": False}
    song = {
        "id": 1,
        "title": "Test Pop Track",
        "artist": "Test Artist",
        "genre": "pop",
        "mood": "happy",
        "energy": 0.8,
        "tempo_bpm": 120,
        "valence": 0.9,
        "danceability": 0.8,
        "acousticness": 0.1,
    }

    score, reasons = score_song(user, song)

    assert score > 0
    assert any("clean/electronic texture bonus" in reason for reason in reasons)
