import os
import pymysql
from dotenv import load_dotenv

load_dotenv()

_connection = None


def get_connection():
    global _connection

    if _connection is not None:
        return _connection

    try:
        _connection = pymysql.connect(
            host=os.getenv("MYSQL_HOST", "localhost"),
            user=os.getenv("MYSQL_USER", "root"),
            password=os.getenv("MYSQL_PASSWORD"),
            database=os.getenv("MYSQL_DATABASE", "opinion_ai"),
            port=int(os.getenv("MYSQL_PORT", "3306")),
            autocommit=True,
            connect_timeout=10
        )

        return _connection

    except Exception as e:
        print(f"MySQL connection failed: {e}")
        raise


def save_prediction(review, sentiment, probabilities):

    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    INSERT INTO Prediction
    (review, sentiment, prob_positive, prob_neutral,
     prob_negative, correct_sentiment)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    cursor.execute(
        sql,
        (
            review,
            sentiment,
            probabilities.get("Positive", 0),
            probabilities.get("Neutral", 0),
            probabilities.get("Negative", 0),
            None
        )
    )

    cursor.close()