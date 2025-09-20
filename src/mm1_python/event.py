from utils.logger_set import get_logger

logger = get_logger(
    debug=False,
    filename=".log/sample.log",
)


def hello_event():
    logger.info("this is event.py")
    return "Hello hello_event"
