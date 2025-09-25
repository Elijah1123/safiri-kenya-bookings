import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    # Use DATABASE_URL from .env, fallback to PostgreSQL
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg2://postgres:newpassword@localhost:5432/mydatabase"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key")

    # M-Pesa settings
    MPESA_CONSUMER_KEY = os.getenv("MPESA_CONSUMER_KEY", "your_key")
    MPESA_CONSUMER_SECRET = os.getenv("MPESA_CONSUMER_SECRET", "your_secret")
    MPESA_SHORTCODE = os.getenv("MPESA_SHORTCODE", "174379")
    MPESA_PASSKEY = os.getenv("MPESA_PASSKEY", "your_lipa_na_mpesa_passkey")
    MPESA_CALLBACK_URL = os.getenv("MPESA_CALLBACK_URL", "https://yourdomain.com/api/confirm-payment")
