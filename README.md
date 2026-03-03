# Fashion Recommendation System

A deep learning-based fashion recommendation system that suggests similar clothing items using computer vision and feature extraction.

## Features

- **Visual Similarity Search**: Upload any fashion image and get 5 similar recommendations
- **Deep Learning**: Uses ResNet50 pre-trained CNN for feature extraction
- **Efficient Search**: K-Nearest Neighbors algorithm for fast similarity matching
- **Web Interface**: Streamlit-based interactive UI for easy image upload
- **Large Dataset**: Supports datasets with 40,000+ fashion images

## Tech Stack

- **Python**
- **TensorFlow/Keras** - Deep learning and ResNet50 model
- **Scikit-learn** - KNN for similarity search
- **Streamlit** - Web application interface
- **NumPy** - Numerical operations

## Project Structure

```
Fashion_Recom_Model/
├── app.py                    # Streamlit web application
├── extract_features.py       # Feature extraction script
├── Fashion_Recom_Model.ipynb # Jupyter notebook with full pipeline
├── .gitignore               # Git ignore rules
└── README.md                # Project documentation
```

## How It Works

1. **Feature Extraction**: ResNet50 extracts 2048-dimensional feature vectors from each image
2. **Similarity Calculation**: KNN algorithm finds the closest matches in feature space
3. **Recommendation**: Returns 5 most visually similar fashion items

## Setup & Installation

### Prerequisites
```bash
pip install tensorflow scikit-learn streamlit numpy pillow
```

### Feature Extraction
Run the feature extraction script on your dataset:
```bash
python extract_features.py
```

This will create:
- `Images_features.pkl` - Extracted feature vectors
- `filenames.pkl` - Corresponding image file paths

### Run the Web App
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

## Usage

1. **Upload an image** of any fashion item
2. **View recommendations** - 5 similar items will be displayed instantly
3. **Explore** different styles and patterns

## Dataset

The system works with any fashion image dataset. The current implementation:
- Supports 44,441+ fashion images
- Processes images in batches
- Automatically handles image resizing and normalization

## Model Architecture

```
Input Image (224x224x3)
    ↓
ResNet50 (pre-trained on ImageNet)
    ↓
Global Max Pooling
    ↓
Feature Vector (2048 dimensions)
    ↓
L2 Normalization
    ↓
K-Nearest Neighbors Search
    ↓
5 Similar Images
```

## Performance

- **Feature Extraction**: ~2 seconds per image (GPU recommended for large datasets)
- **Recommendation**: Instant search from pre-computed features
- **Accuracy**: High visual similarity matching based on deep learning features

## Key Features

- **No Manual Tagging**: Pure visual similarity, no category labels needed
- **Scalable**: Can handle large image databases efficiently
- **Cross-Category**: Finds similar items across different clothing types
- **Real-time**: Fast inference for user uploads

## Future Enhancements

- [ ] Multi-modal recommendations (text + image)
- [ ] User preference learning
- [ ] Price-based filtering
- [ ] Seasonal trend analysis
- [ ] Mobile app interface

## License

MIT License

## Author

Aisiri Anand

---

**Note**: Large dataset files (`Images_features.pkl`, `filenames.pkl`, and `dataset fashion/` folder) are excluded from git tracking via `.gitignore` due to size constraints. Run `extract_features.py` to generate these files locally.
