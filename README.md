# Cinematique: Movie Recommender System

A simple, interactive web application that provides movie recommendations based on textual similarity (genres, keywords, and overviews) and fetches real-time posters.

## 📁 Repository Structure

* `app.py` - The main Streamlit web application interface.
* `main.py` - A separate FastAPI backend service layout.
* `Dockerfile` - The blueprint for containerizing the application.
* `models/` - Contains the pre-trained data files (`movies_list.pkl` and `tfidf_matrix.pkl`).
* `code/` - Contains the original Jupyter Notebook (`movies.ipynb`).

## 🚀 How to Run Locally

### Using Docker
1. Build the image:
   ```bash
   docker build -t cinematique-app .

```

2. Run the container:
```bash
docker run -p 8501:8501 cinematique-app

```


3. Open your browser and go to `http://localhost:8501`.

### Using Python Natively

1. Install requirements:
```bash
pip install -r requirements.txt

```


2. Run the Streamlit app:
```bash
streamlit run app.py

```



