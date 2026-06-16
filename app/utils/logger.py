import logging

# Configure logging
logging.basicConfig(
    filename="farmer_assistant.log",   # log file will be created in project root
    level=logging.INFO,                # levels: DEBUG, INFO, WARNING, ERROR, CRITICAL
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)
