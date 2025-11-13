# Smart FoodSaver — Project Document

## Title
Smart FoodSaver — AI for Spoilage Detection & Recipe Suggestions

## Abstract
Smart FoodSaver is an AI-assisted system to detect spoilage stages (Fresh, Spoiling, Spoiled) of perishable foods using image classification and suggest recipes for ingredients that are still usable. The goal is to reduce household food waste through timely detection and actionable suggestions.

## Methodology
- Data collection: Fruits360 + custom images labeled into three classes.
- Model: CNN implemented in TensorFlow/Keras trained on 128x128 RGB images.
- Deployment: Flask web app provides an upload interface and presents results + recipe suggestions.

## Experiments & Results (placeholder)
Include accuracy, confusion matrix, sample predictions, and qualitative analysis.

## Future Work
- Integrate with a recipe API (Spoonacular) for tailored suggestions.
- Add push reminders and fridge inventory tracking.
- Improve model with larger datasets and explainability (Grad-CAM).

## Conclusion
Smart FoodSaver demonstrates a practical application of computer vision to reduce food waste and encourage sustainable kitchen habits.

