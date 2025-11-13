# Dataset instructions

Recommended datasets:
- Fruits360 (https://www.kaggle.com/datasets/moltean/fruits) — use as base and label fresh/spoiled variants.
- Create a custom dataset by photographing items at different spoilage stages.

Expected layout:
```
dataset/images/
  Fresh/
    apple_001.jpg
    banana_001.jpg
  Spoiling/
    apple_010.jpg
  Spoiled/
    apple_025.jpg
```

Sample labels file (provided `labels_sample.csv`) contains mapping for a few example filenames.

**Notes**
- Images should be RGB, consistent size will help (128x128 used in sample scripts).
- You can augment the data using `ImageDataGenerator` already in `model/train_model.py`.
