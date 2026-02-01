import logging
import os
from datetime import datetime

class Log_Maker:
    @staticmethod
    def log_gen(test_name="test_run"):
        """
        Generates a logger with a timestamped log file for each test run.

        :param test_name: Optional name of the test, used in the log filename.
        :return: Configured logger object
        """

        # 🔹 Determine project root
        BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        # 🔹 Logs folder path
        LOG_DIR = os.path.join(BASE_DIR, "logs")
        os.makedirs(LOG_DIR, exist_ok=True)  # create folder if missing

        # 🔹 Timestamp for unique log file
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        # 🔹 Full log file path
        LOG_FILE = os.path.join(LOG_DIR, f"{test_name}_{timestamp}.log")

        # 🔹 Configure logging
        logging.basicConfig(
            filename=LOG_FILE,
            format="%(asctime)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
            force=True
        )

        # 🔹 Create logger object
        logger = logging.getLogger()
        logger.setLevel(logging.INFO)

        return logger
