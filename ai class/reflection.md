# Reflection — What I Learned

## What This Project Taught Me

This project showed me that recommendation systems do not have to be complicated to feel useful. Even a simple weighted scorer can produce results that look smart when the inputs are clean and the data is well structured. At the same time, it also showed me how quickly a recommender can become fragile when the dataset is small or the preferences are incomplete.

## Helpful AI Output vs. Flawed AI Output

One helpful result was the High-Energy Pop profile. It correctly surfaced songs like Sunrise City and Gym Hero, which matched the genre, mood, and energy I expected. That felt like a strong example of the system working well because the user profile and the song metadata were aligned.

One flawed result appeared when I removed the mood signal during experimentation. The Chill Lofi profile started treating chill and focused songs almost the same, even though those are different listening experiences. That made it clear that a model can still look reasonable while giving the wrong kind of recommendation.

## Limits and Biases

The biggest limitation is the size of the catalog. With only 18 songs, the recommender cannot offer much variety, and the output is strongly shaped by which genres happen to be present. If a genre is underrepresented in the data, the user gets fewer good options no matter how well the scoring rule is tuned.

The system also has bias built into the weights. Genre is worth the most points, so genre preference can dominate the ranking even when a different song matches the mood and energy better. That creates a filter-bubble effect because the system keeps reinforcing the user’s stated favorite style.

Another limitation is that the system uses a single energy number to represent something that is much more complex in real music. Energy in a song can come from tempo, percussion, vocals, or instrumentation, but the model compresses all of that into one value.

## Could the AI Be Misused?

Yes, but mostly in the sense of over-trust. A person could assume the top recommendation is objectively the best choice when it is really just the highest-scoring match under a few hand-written rules. Someone could also mistake the ranking for a full picture of taste, even though it ignores history, social context, lyrics, and diversity.

The way to prevent that is to keep the explanations visible, show confidence and evaluation results, and be honest that the system is only a small educational recommender.

## Collaboration With AI During the Project

I used AI assistance to help brainstorm evaluation ideas, testing strategies, and ways to make the project more aligned with the rubric. That was useful because it helped me notice missing pieces like reliability reporting and clearer documentation.

The downside was that AI suggestions were sometimes too generic. For example, broad advice about "improving recommendations" was not always useful for a small CSV-based project like this one. I had to decide which suggestions actually fit the codebase and ignore the ones that would have overcomplicated the design.

## What Surprised Me During Testing

What surprised me most was how sensitive the rankings were to small changes in the score formula. A tiny weight change could move songs up or down in a way that felt meaningful. That made me realize how much recommendation behavior depends on design choices that look minor on paper.

I was also surprised by how important logging and tests became. Once I added input validation and a reliability check, the project felt much more like a real system instead of just a demo script.

## Why I Built It This Way

I kept the system rule-based because the goal was clarity, not model complexity. A small, explainable system is easier to understand, easier to test, and easier to document. For this assignment, that was more valuable than using a black-box approach.

## Final Reflection

This project changed how I think about AI recommendations. I used to associate recommendation systems with something highly intelligent and opaque. Now I see that a lot of the value comes from structured data, clear rules, and careful evaluation. The project also made me more aware that bias often comes from missing data and narrow assumptions, not just from bad code.
