# 🎬 CineMatch AI

> **Collaborative Filtering Recommendation Engine:** An AI-powered API that suggests movies based on user similarity patterns using the MovieLens dataset.

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-High_Performance-009688?style=for-the-badge&logo=fastapi)
![Scikit-Learn](https://img.shields.io/badge/Scikit_Learn-Machine_Learning-F7931E?style=for-the-badge&logo=scikit-learn)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458?style=for-the-badge&logo=pandas)

**CineMatch AI** is a recommendation system that leverages **Item-Based Collaborative Filtering**. It processes thousands of user ratings to build a high-dimensional vector space and calculates **Cosine Similarity** between movies to provide personalized recommendations in real-time via a RESTful API.

---

## 🎯 Key Features

* **🧠 Machine Learning Core:** Implements **Cosine Similarity** algorithms using `scikit-learn` to find mathematical relationships between movies.
* **⚡ High-Performance API:** Built with **FastAPI** for asynchronous, low-latency response times.
* **📊 Data Engineering:** Merges and processes complex CSV datasets (MovieLens) into interaction matrices using **Pandas**.
* **🔍 Interactive Docs:** Includes built-in Swagger UI for testing endpoints without writing code.

---

## 🏗️ Architecture

```mermaid
graph LR
    A[MovieLens Dataset] --> B(Pandas Preprocessing)
    B --> C{Cosine Similarity Matrix}
    C --> D[Recommendation Engine]
    E[User Request /API] --> D
    D --> F[JSON Response]

```

---

## 🛠️ Technology Stack

| Component | Technology | Description |
| --- | --- | --- |
| **Language** | Python 3.12 | Core Logic |
| **API Framework** | FastAPI | REST Interface |
| **Server** | Uvicorn | ASGI Web Server |
| **ML Library** | Scikit-Learn | Similarity Computation |
| **Data Manipulation** | Pandas | Matrix Operations |
| **Dataset** | MovieLens Small | 100k Ratings, 9k Movies |

---

## 🚀 Installation & Setup

### 1. Prerequisites

* **Python 3.10+**
* **Poetry** (Dependency Manager)

### 2. Clone & Install

```bash
git clone [https://github.com/YOUR_USERNAME/CineMatchAI.git](https://github.com/YOUR_USERNAME/CineMatchAI.git)
cd CineMatchAI
poetry install

```

### 3. Dataset Setup

Download the [MovieLens Small Dataset](https://www.google.com/search?q=https://files.grouplens.org/datasets/movielens/ml-latest-small.zip) and extract it into the `dataset/` folder.

* **Required structure:** `dataset/ml-latest-small/movies.csv`

---

## 💡 Usage

### 1. Start the Server

Launch the API server using Uvicorn.

```bash
poetry run python main.py

```

### 2. Access the API

* **Swagger UI:** Open `http://127.0.0.1:8000/docs` in your browser.
* **Test Endpoint:**
* `GET /recommend?title=Toy Story (1995)`



### 3. Example Response

```json
{
  "source_movie": "Toy Story (1995)",
  "recommendations": [
    "Toy Story 2 (1999)",
    "Jurassic Park (1993)",
    "Independence Day (a.k.a. ID4) (1996)",
    "Star Wars: Episode IV - A New Hope (1977)",
    "Forrest Gump (1994)"
  ]
}

```

---

## 📁 Project Structure

```
CineMatchAI/
├── 📂 dataset/            # MovieLens raw data (Ignored by Git)
├── 📂 src/
│   └── 📄 recommender.py  # ML Engine Logic
├── 📄 main.py             # API Entry Point
├── 📄 pyproject.toml      # Dependencies
├── 📄 poetry.lock         # Locked Dependencies
├── 📄 .gitignore          # Git Configuration
└── 📄 README.md           # Documentation

```

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/NewAlgorithm`)
3. Commit your Changes
4. Push to the Branch
5. Open a Pull Request

---

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.