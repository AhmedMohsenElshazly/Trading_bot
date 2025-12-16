from finbert_utils import estimate_sentiment
import unittest

class TestFinBERTUtils(unittest.TestCase):

    def test_estimate_sentiment_positive(self):
        news = ["The company reported record profits this quarter!"]
        probability, sentiment = estimate_sentiment(news)
        self.assertEqual(sentiment, "positive")
        self.assertGreater(probability.item(), 0.5)

    def test_estimate_sentiment_negative(self):
        news = ["The stock price fell significantly after the news!"]
        probability, sentiment = estimate_sentiment(news)
        self.assertEqual(sentiment, "negative")
        self.assertGreater(probability.item(), 0.5)

    def test_estimate_sentiment_neutral(self):
        news = ["The company is expected to maintain its current performance."]
        probability, sentiment = estimate_sentiment(news)
        self.assertEqual(sentiment, "neutral")
        self.assertGreater(probability.item(), 0.5)

    def test_empty_news(self):
        probability, sentiment = estimate_sentiment([])
        self.assertEqual(sentiment, "neutral")
        self.assertEqual(probability, 0)

if __name__ == '__main__':
    unittest.main()