Model directory:
- `train_model.py` — training script (expects directory with subfolders Fresh, Spoiling, Spoiled)
- `infer.py` — simple inference wrapper used by Flask app
- After training, `model/spoilage_cnn.h5` will be saved and used by the app.
