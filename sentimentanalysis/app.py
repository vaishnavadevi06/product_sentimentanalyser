from flask import Flask, request, jsonify
from flask_cors import CORS
from scraping import scrape_amazon, scrape_flipkart
from textblob import TextBlob
app = Flask(__name__)
CORS(app)
def analyze_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0.1:
        return "positive"
    elif polarity < -0.1:
        return "negative"
    else:
        return "neutral"
@app.route("/api/reviews", methods=["GET"])
def get_reviews():
    product = request.args.get("product")
    source = request.args.get("source", "both")
    if not product:
        return jsonify({"error": "Product query parameter is required"}), 400
    all_reviews = []
    if source in ["amazon", "both"]:
        try:
            amazon_reviews = scrape_amazon(product, limit=10)
            for r in amazon_reviews:
                all_reviews.append({
                    "source": "Amazon",
                    "review": r,
                    "sentiment": analyze_sentiment(r)
                })
        except Exception as e:
            all_reviews.append({"source": "Amazon", "error": str(e)})
    if source in ["flipkart", "both"]:
        try:
            flipkart_reviews = scrape_flipkart(product, limit=10)
            for r in flipkart_reviews:
                all_reviews.append({
                    "source": "Flipkart",
                    "review": r,
                    "sentiment": analyze_sentiment(r)
                })
        except Exception as e:
            all_reviews.append({"source": "Flipkart", "error": str(e)})

    return jsonify(all_reviews)
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to the Sentiment API! Use /api/reviews?product=your_product&source=amazon|flipkart|both"
    })
if __name__ == "__main__":
    app.run(debug=True)