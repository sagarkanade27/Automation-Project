import logging
import os


class LogGen:

    @staticmethod
    def loggen():
        project_dir = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )

        log_dir = os.path.join(project_dir, "Logs")
        os.makedirs(log_dir, exist_ok=True)

        log_file = os.path.join(log_dir, "automation.log")

        logger = logging.getLogger("AutomationLogger")
        logger.setLevel(logging.INFO)
        logger.propagate = False

        if not logger.handlers:
            handler = logging.FileHandler(
                log_file, mode="a", encoding="utf-8"
            )

            formatter = logging.Formatter(
                "%(asctime)s : %(levelname)s : %(message)s"
            )

            handler.setFormatter(formatter)
            logger.addHandler(handler)

        return logger