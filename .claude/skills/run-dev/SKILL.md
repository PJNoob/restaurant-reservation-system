---
name: run-dev
description: Regenerate the restaurant dataset and launch the Streamlit app in the correct order. Use when the user asks to run, start, or launch the GoodFoods app locally.
---

Run these steps in order — skipping the first step or running it from the wrong directory crashes the app on startup:

1. Regenerate the restaurant dataset. This must be run from inside `data/` because the generator writes to the relative path `restaurants.json`, not `data/restaurants.json`:
   ```bash
   cd data && python restaurant_generator.py && cd ..
   ```
   Skip this step only if `data/restaurants.json` already exists and is non-empty/valid JSON.

2. Launch the Streamlit app from the repo root:
   ```bash
   streamlit run app.py
   ```
   Serves at http://localhost:8501.

3. Confirm `.env` exists with `LLM_API_KEY` set (copy from `.env.example` if missing) — the app will fail on any LLM call without it.

If the app crashes immediately at startup with a JSON decode error, it's almost always because step 1 was skipped or `data/restaurants.json` is empty.
