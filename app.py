from email import header
from operator import index
from flask import Flask, request, render_template, jsonify
from model import SentimentRecommenderModel


app = Flask(__name__)

sentiment_model = SentimentRecommenderModel()


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def prediction():
    try:
        user = request.form.get('userName', '').strip().lower()
        if not user:
            return render_template("index.html", message="Please enter a valid user name.")
        items = sentiment_model.getSentimentRecommendations(user)
        if items is not None:
            return render_template("index.html", column_names=items.columns.values, row_data=list(items.values.tolist()), zip=zip)
        else:
            return render_template("index.html", message="User Name doesn't exist, No product recommendations at this point of time!")
    except Exception as e:
        app.logger.error(f"Error in prediction: {e}")
        return render_template("index.html", message="An error occurred. Please try again.")


@app.route('/predictSentiment', methods=['POST'])
def predict_sentiment():
    # get the review text from the html form
    review_text = request.form["reviewText"]
    print(review_text)
    pred_sentiment = sentiment_model.classify_sentiment(review_text)
    print(pred_sentiment)
    return render_template("index.html", sentiment=pred_sentiment)


if __name__ == '__main__':
    app.run()
