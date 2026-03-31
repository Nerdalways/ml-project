# Movie Recommender System 🎬

A machine learning-based recommendation engine that predicts user preferences using Natural Language Processing (NLP). This project utilizes a hybrid filtering approach to suggest movies based on content similarity.

## 🚀 Live Demo
[Insert your Streamlit Cloud Link Here if deployed]

## 📌 Project Overview
This project implements a recommendation engine using **Python** and **Scikit-Learn**. It analyzes movie metadata (genres, keywords, cast, and crew) to find similarities between titles.

### Key Features:
- **Content-Based Filtering:** Recommends movies similar to a user's favorite based on metadata.
- **NLP Implementation:** Utilizes **TF-IDF Vectorization** (or Bag of Words) to process textual data.
- **Similarity Scoring:** Uses **Cosine Similarity** to calculate the distance between movie vectors.
- **Interactive UI:** Built with **Streamlit** for a seamless, real-time user experience.

## 🛠️ Tech Stack
- **Language:** Python
- **Libraries:** Pandas, NumPy, Scikit-Learn, NLTK
- **Frontend:** Streamlit
- **Dataset:** [TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)

## 📂 Dataset Information
The system uses two main files from the TMDB dataset:
1. `tmdb_5000_movies.csv`: Contains details like budget, genres, and overview.
2. `tmdb_5000_credits.csv`: Contains cast and crew information.

## ⚙️ Installation & Setup
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Nerdalways/ml-project.git](https://github.com/Nerdalways/ml-project.git)
   cd ml-project
