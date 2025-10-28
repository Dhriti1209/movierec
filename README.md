# movierec
This project recommends similar movies based on your favorite pick. It uses cosine similarity on movie feature vectors and displays movie posters fetched dynamically from The Movie Database (TMDB).
The frontend is built with Streamlit, featuring a colorful and appealing UI.
| Component     | Technology               |
| ------------- | ------------------------ |
| Frontend UI   | Streamlit                |
| Backend       | Python                   |
| Data Handling | Pandas, Pickle           |
| API           | TMDB API                 |
| ML Model      | Cosine similarity matrix |

📂 Project Structure

📁 Movie Recommender System

│

├── app.py              # Main Streamlit application

├── movies.pkl          # Movie data (vectorized)

├── similarity.pkl      # Precomputed similarity scores

└── README.md           # Documentation

🔑 Setup Instructions

1️⃣ **Clone the repository**
git clone https://github.com/Dhriti1209/movierec.git
cd movierec


2️⃣ **Install dependencies**
pip install -r requirements.txt


If requirements.txt isn’t provided, install manually:

pip install streamlit pandas requests

3️⃣ **Add your TMDB API key**

Inside app.py, replace this with your key:

api_key = "YOUR_API_KEY"

4️⃣ **Run app**
streamlit run app.py
🎨 UI Preview
![WhatsApp Image 2025-10-27 at 17 37 31_bba10052](https://github.com/user-attachments/assets/77f25eb4-e975-45ff-9c3e-3823136c817e)
