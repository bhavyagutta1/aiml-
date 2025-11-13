# Smart FoodSaver — AI for Spoilage Detection & Recipe Suggestions

**Project:** Smart FoodSaver  
**Description:** Image-based ML system that classifies perishable food items into Fresh / Spoiling / Spoiled and recommends recipes for usable ingredients.

## Contents in this package
- `app/` — Flask web app (simple demo)
- `model/` — Training & inference scripts (TensorFlow/Keras)
- `dataset/` — Dataset instructions + sample labels CSV
- `docs/` — Project document, report, and presentation (markdown slides)
- `requirements.txt` — Python dependencies
- `LICENSE` — MIT (recommended)

## Quick start (local)
1. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Prepare dataset as described in `dataset/README.md`.
3. Train model (optional):
   ```bash
   python model/train_model.py --data_dir dataset/images --epochs 10
   ```
4. Run demo web app:
   ```bash
   python app/app.py
   ```
5. Open `http://127.0.0.1:5000` and upload a food image.

## How to publish to GitHub
1. Initialize git: `git init`
2. Add files: `git add .`
3. Commit: `git commit -m "Initial SmartFoodSaver upload"`
4. Create repo on GitHub and push:
   ```bash
   git remote add origin https://github.com/<your-username>/SmartFoodSaver.git
   git branch -M main
   git push -u origin main
   ```

---  
If you want, I can create the GitHub repo for you if you provide necessary access tokens/permissions (not recommended to share tokens here). Instead, download this zip and push it manually to your GitHub.
