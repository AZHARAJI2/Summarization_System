class ModelConfig:
    # Use DistilBART for faster inference with great quality
    DEFAULT_MODEL = "sshleifer/distilbart-cnn-6-6"
    
    # Default parameters for generation
    MAX_LENGTH = 150
    MIN_LENGTH = 40
    DO_SAMPLE = False
