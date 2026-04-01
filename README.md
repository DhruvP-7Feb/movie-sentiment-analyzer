\# 🎬 Movie Review Sentiment Analyzer



A machine learning web app that classifies movie reviews as \*\*Positive\*\* or \*\*Negative\*\*.



!\[Python](https://img.shields.io/badge/Python-3.10-blue)

!\[Flask](https://img.shields.io/badge/Flask-2.0-green)

!\[Scikit-learn](https://img.shields.io/badge/Scikit--learn-ML-orange)



\---



\## 🚀 Live Demo

> Run locally — see setup below



\---



\## 🧠 How It Works

```

Raw Review Text

&#x20;     ↓

Text Cleaning (lowercase, remove HTML/URLs)

&#x20;     ↓

TF-IDF Vectorization (20,000 features)

&#x20;     ↓

Logistic Regression / Naive Bayes

&#x20;     ↓

Positive ✅  or  Negative ❌

```



\---



\## 📊 Model Performance



| Model | Accuracy |

|-------|----------|

| Logistic Regression | 89.2% |

| Naive Bayes | 86.7% |



\---



\## 🛠️ Tech Stack



| Layer | Technology |

|-------|-----------|

| Language | Python |

| ML Library | Scikit-learn |

| Vectorizer | TF-IDF |

| Models | Logistic Regression, Naive Bayes |

| Backend | Flask |

| Frontend | HTML, CSS, JavaScript |

| Dataset | IMDB 50K Movie Reviews (Kaggle) |



\---



\## ⚙️ Setup \& Run



\### 1. Clone the repo

```bash

git clone https://github.com/DhruvP-7Feb/movie-sentiment-analyzer.git

cd movie-sentiment-analyzer

```



\### 2. Install dependencies

```bash

pip install -r requirements.txt

```



\### 3. Run the app

```bash

python app.py

```



\### 4. Open in browser

```

http://localhost:5000

```



\---



\## 📁 Project Structure

```

movie-sentiment-analyzer/

├── app.py                  # Flask backend

├── lr\_model.pkl            # Trained LR model

├── tfidf\_vectorizer.pkl    # TF-IDF vectorizer

├── requirements.txt        # Dependencies

├── sentiment\_analyzer.ipynb # Training notebook

└── templates/

&#x20;   └── index.html          # Frontend UI

```



\---



\## 📓 Training



The model was trained in Google Colab using the

\[IMDB Dataset of 50K Movie Reviews](https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews).



Open `sentiment\_analyzer.ipynb` in Colab and run all cells to retrain.



\---



\## 👤 Author

Made by \*\*Dhruv Parsana\*\*

