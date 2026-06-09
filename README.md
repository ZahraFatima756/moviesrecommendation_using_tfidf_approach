# 🎬 Cinematique: Content-Based Movie Recommender System

Cinematique is an end-to-end, containerized web application that delivers personalized movie recommendations using natural language processing (NLP). By analyzing textual features such as genres, keywords, and plot overviews, the system calculates semantic similarity to recommend similar films. It features a sleek Streamlit frontend, a decoupled FastAPI backend architecture layout, and real-time poster fetching via TheMovieDB (TMDB) API.

---

## 🚀 Key Features

* **Content-Based Filtering:** Leverages TF-IDF vectorization and Cosine Similarity to find semantic matches based on metadata and plot summaries.
* **Dynamic UI:** Built with Streamlit for a smooth, responsive, and image-rich user experience.
* **Production-Ready Architecture:** Includes a blueprint for a decoupled FastAPI backend service to separate business logic from the presentation layer.
* **Fully Containerized:** Packaged with Docker to ensure consistent, environment-agnostic deployment.
* **Live Metadata Enrichment:** Fetches high-quality movie posters in real-time utilizing the TMDB API.

---
## 🛠️ Tech Stack & Architecture

* **Frontend:** Streamlit
* **Backend Layout:** FastAPI
* **Machine Learning & NLP:** Python, Scikit-Learn, Pandas, NumPy
* **Containerization:** Docker
* **Serialization:** Pickle (`.pkl`)

### The Pipeline
```

[Raw Movie Data] ➔ [TF-IDF Vectorization] ➔ [Cosine Similarity Matrix] ➔ [Serialized Models (.pkl)]
↓
[Streamlit UI] 🔀 [FastAPI Backend] ➔ [TMDB API (Posters)] ⚡ ═════════════════╝

```

---

## 📁 Repository Structure
```text
├── code/
│   └── movies.ipynb          # Original exploratory data analysis & model prototyping
├── models/
│   ├── movies_list.pkl       # Serialized DataFrame containing processed movie metadata
│   └── tfidf_matrix.pkl      # Serialized TF-IDF matrix for similarity calculations
├── app.py                    # Main Streamlit web application interface
├── main.py                   # Decoupled FastAPI backend service layout
├── Dockerfile                # Blueprint for containerizing the application
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation

```

---
## ⚡ Getting Started

### Prerequisites

Before running the project, you need to obtain a TMDB API key:

1. Create an account on [TheMovieDB](https://www.themoviedb.org/).
2. Navigate to your account settings to generate an API key.
3. Replace the placeholder API key in `app.py` with your credentials.

---

### Option 1: Running via Docker (Recommended)

Ensure you have Docker installed on your machine.

1. **Build the Docker Image:**
```bash
docker build -t cinematique-app .

2. **Run the Container:**
```bash
docker run -p 8501:8501 cinematique-app

```
3. **Access the App:**
Open your browser and navigate to `http://localhost:8501`.

---
### Option 2: Local Native Python Setup

1. **Clone the repository and navigate into it:**
```bash
git clone [https://github.com/yourusername/cinematique.git](https://github.com/yourusername/cinematique.git)
cd cinematique

```


2. **Create and activate a virtual environment:**
```bash
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

```
3. **Install dependencies:**
```bash
pip install -r requirements.txt

```
4. **Run the Streamlit application:**
```bash
streamlit run app.py

```
---

## 🧠 How It Works Under the Hood

1. **Vectorization:** The system concatenates textual features (`genres`, `keywords`, `overview`, `cast`, `crew`) into a single "tags" string for each movie. It then converts these text strings into numerical vectors using **TF-IDF (Term Frequency-Inverse Document Frequency)**.
2. **Similarity Metric:** When a user selects a movie, the system computes the **Cosine Similarity** between that movie's vector and all other vectors in the dataset.
3. **Recommendation Engine:** The top $N$ closest vectors (highest cosine similarity scores) are selected, their metadata is fetched from the local pickle files, and their respective posters are queried live from the TMDB API.

---

## 📈 Future Roadmaps & Enhancements

* [ ] **Full FastAPI Integration:** Fully migrate the recommendation engine logic to the FastAPI backend and have Streamlit communicate purely via HTTP requests.
* [ ] **Hybrid System:** Incorporate collaborative filtering using user rating data to improve recommendation diversity.
* [ ] **CI/CD Pipeline:** Implement GitHub Actions to automate Docker image builds and deployment to cloud registries.

```
***
