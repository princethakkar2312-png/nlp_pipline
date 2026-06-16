from flask import Flask, render_template, request
import nltk

nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

app = Flask(__name__)

stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        text = request.form["text"]

        tokens = word_tokenize(text)

        filtered = []
        for word in tokens:
            if word.lower() not in stop_words:
                filtered.append(word)

        lemmas = []
        for word in filtered:
            lemmas.append(lemmatizer.lemmatize(word))

        result = {
            "tokens": tokens,
            "lemmas": lemmas
        }

    return render_template("index.html", result=result)
if __name__ == "__main__":
    app.run(debug=True)