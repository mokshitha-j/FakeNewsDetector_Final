# FakeNewsDetector_Final

## Fake News Detector – Multilingual, ML-Powered Web Application

### 1. Project Overview

Fake News Detector is a machine learning-based web application developed using Python and Streamlit. It analyzes news statements and predicts whether the given news may be **Real, Fake, or Unpredictable**.

The application supports multiple Indian languages and combines machine learning classification, language detection, translation, keyword highlighting, credibility scoring, and user feedback.

### 2. Features

- **Multilingual Support:** Supports English, Hindi, Kannada, Tamil, and Telugu.
- **Language Detection:** Automatically identifies the language of the entered news text.
- **Text Translation:** Translates non-English news text into English for easier analysis.
- **Fake News Detection:** Uses a trained machine learning model for classification.
- **Credibility Score:** Displays a credibility score along with the prediction.
- **Keyword Highlighting:** Highlights suspicious keywords in the submitted news.
- **Explanation Generator:** Provides explanations for the prediction.
- **Dataset Verification:** Checks whether the submitted news matches an entry in the training dataset.
- **User Feedback System:** Allows users to like or dislike predictions and records their feedback.

### 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | Web application interface |
| Scikit-learn | Machine learning |
| TF-IDF | Text vectorization |
| Joblib | Model and vectorizer loading |
| Pandas | Dataset handling |
| Langdetect | Language detection |
| Deep Translator | Language translation |

### 4. Project Structure

```text
FakeNewsDetector_Final/
│
├── data/
│   ├── app.txt
│   ├── feedback.csv
│   ├── feedback_handler.py
│   └── training_sample.csv
│
├── model/
│   ├── model.pkl
│   └── vectorizer.pkl
│
├── modules/
│   ├── credibility_score.py
│   ├── feedback_handler.py
│   ├── image_tools.py
│   ├── language_awareness.py
│   └── source_check.py
│
├── .gitignore
├── app.py
├── datatrusted_sources.txt
├── train_model.py
├── requirements.txt
└── README.md
```

### 5. Installation and Setup

**Step 1: Clone the repository**

```bash
git clone https://github.com/mokshitha-j/FakeNewsDetector_Final.git
```

**Step 2: Navigate to the project directory**

```bash
cd FakeNewsDetector_Final
```

**Step 3: Create a virtual environment**

```bash
python -m venv .venv
```

**Step 4: Activate the virtual environment**

For Windows:

```bash
.venv\Scripts\activate
```

**Step 5: Install the required dependencies**

```bash
pip install -r requirements.txt
```

### 6. Running the Application

Run the following command:

```bash
streamlit run app.py
```

The application will open in your default web browser.

### 7. How It Works

1. The user enters a news statement into the application.
2. The application detects the language of the submitted text.
3. Non-English text can be translated into English.
4. The input is cleaned and checked against the training dataset.
5. If the input matches an existing dataset entry, the trained machine learning model generates a prediction.
6. The application displays the prediction, credibility score, highlighted keywords, and explanation.
7. Users can submit feedback through the Like and Dislike options.

### 8. Future Enhancements

- Improve prediction accuracy using larger and more diverse datasets.
- Integrate reliable external news verification sources.
- Enhance multilingual text processing.
- Improve model explainability.
- Expand the feedback-based improvement mechanism.

### 9. Disclaimer

This application is developed for educational purposes. Its predictions are machine learning-based assessments and should not be treated as definitive verification of news authenticity.

### 10. Author

**Mokshitha J**

GitHub: https://github.com/mokshitha-j

### 11. Application Screenshots

### Home Page and Prediction
![Home Page and Prediction](Screenshots/home%20%26%20prediction.png)

### Highlighting and Explanation
![Highlighting and Explanation](Screenshots/highlight%20%26%20explanation.png)

### User Feedback
![Feedback](Screenshots/feedback.png)