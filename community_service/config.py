import os
from dotenv import load_dotenv
from pathlib import Path

# Load .env file from the same directory as this config file
env_path = Path(__file__).parent / '.env'
load_dotenv(dotenv_path=env_path)

class Config:
    # API Configuration
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
    
    # Generation Targets
    DAILY_TARGET = 1000
    TEMPLATE_ENGINE_TARGET = 500  # ideas per day
    RAG_ENGINE_TARGET = 300
    CREATIVE_ENGINE_TARGET = 200
    
    # Validation Thresholds
    UNIQUENESS_THRESHOLD = 0.95  # Relaxed for hash-based embeddings
    FEASIBILITY_MIN_SCORE = 0.6
    
    # Database
    DATABASE_PATH = 'database/ideas.db'
    
    # Generation Settings
    BATCH_SIZE = 50  # Generate ideas in batches
    MAX_RETRIES = 3
    
    # Demo Mode (uses pre-generated samples if no API key)
    DEMO_MODE = not bool(OPENAI_API_KEY)
    
    # Model Settings
    EMBEDDING_MODEL = 'all-MiniLM-L6-v2'
    LLM_MODEL = 'gpt-4-turbo-preview'
    LLM_TEMPERATURE = 0.8
    
    # Categories
    CATEGORY = 'Community Service & Social Impact'
