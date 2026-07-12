# Product Requirements Document (PRD): Movie Review Sentiment Analyzer

## 1. Introduction
The **Movie Review Sentiment Analyzer** is a machine learning-based web application designed to classify user-provided movie reviews into **Positive** or **Negative** sentiments. This project leverages natural language processing (NLP) techniques and a pre-trained classification model to analyze and evaluate text in real time.

## 2. Objective
To provide a fast, accurate, and user-friendly interface for determining the sentiment of a movie review, achieving high accuracy through established machine learning algorithms like Logistic Regression.

## 3. Key Features
- **Real-time Sentiment Analysis**: Users can paste or type a movie review and get immediate sentiment feedback (Positive or Negative).
- **Confidence Scoring**: Displays the model's probability/confidence level in its sentiment prediction.
- **Word Count Analysis**: Calculates and displays the total word count of the processed review.
- **Robust Text Preprocessing**: Automatically cleans input text before analysis by converting to lowercase, removing HTML tags, eliminating URLs, and stripping out non-alphabetic characters.

## 4. Technical Architecture
- **Programming Language**: Python
- **Backend Framework**: Flask
- **Frontend**: HTML, CSS, JavaScript (via Jinja2 templates)
- **Machine Learning**: 
  - **Library**: Scikit-learn
  - **Text Representation**: TF-IDF Vectorizer (20,000 features)
  - **Primary Model**: Logistic Regression (Accuracy: ~89.2%) 
  - **Alternative Model**: Naive Bayes (Accuracy: ~86.7%)
- **Training Dataset**: IMDB 50K Movie Reviews (Kaggle)

## 5. API Specifications
### Endpoint: `/predict`
- **Method**: `POST`
- **Content-Type**: `application/json`
- **Description**: Accepts a JSON payload containing the movie review and returns the predicted sentiment, model confidence, and the review's word count.

**Request Body**:
```json
{
  "review": "I absolutely loved this movie! The acting was phenomenal."
}
```

**Success Response (200 OK)**:
```json
{
  "sentiment": "positive",
  "confidence": 0.945,
  "word_count": 9
}
```

**Error Response (400 Bad Request)**:
```json
{
  "error": "No review provided"
}
```

## 6. User Flow
1. **Input**: User navigates to the web application's root URL (`/`) and enters a movie review into the provided text area.
2. **Action**: User submits the review for analysis.
3. **Processing**: The frontend sends an asynchronous `POST` request to the `/predict` API endpoint.
4. **Backend Execution**:
    - Validates the input.
    - Cleans the raw text (HTML removal, lowercase, alphanumeric filtering).
    - Vectorizes the cleaned text using the loaded TF-IDF vectorizer (`tfidf_vectorizer.pkl`).
    - Predicts the sentiment class and calculates probabilities using the Logistic Regression model (`lr_model.pkl`).
5. **Output**: The frontend receives the JSON response and displays the Sentiment Result (Positive/Negative), Confidence Percentage, and Word Count to the user.

## 7. Non-Functional Requirements
- **Performance**: Model inference should be optimized for low latency, providing near-instantaneous feedback to the user.
- **Consistency**: The text cleaning function used during runtime inference must precisely match the logic used during model training to ensure valid feature extraction and prediction accuracy.
- **Portability**: The application should be easy to run locally given the required dependencies and serialized model files.

## 8. Future Enhancements
- **Granular Sentiment**: Support for multi-class sentiment analysis (e.g., Highly Positive, Neutral, Highly Negative).
- **Batch Processing**: Allow users to upload a file (e.g., CSV, TXT) containing multiple reviews for bulk analysis.
- **Model Retraining Pipeline**: Implement a mechanism to periodically retrain the model with new user-submitted data or corrected feedback.
- **Cloud Deployment**: Containerize the application (Docker) and deploy to platforms like AWS, GCP, or Render for global accessibility.
