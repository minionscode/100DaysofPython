import logging

logging.basicConfig(filename="student_app.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

logger = logging.getLogger()