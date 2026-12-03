import logging

logging.basicConfig(
    level=logging.CRITICAL,  # Set the logging level to CRITICAL
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)
print(logger)
# Generate log messages
logging.debug("This is a debug message")
logging.info("Attendance calculation started")
logging.warning("Attendance threshold is not configured")
logging.error("Invalid attendance values")
logging.critical("Application encountered a critical problem")