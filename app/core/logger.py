from app.services.log_service import LogService

log_service = LogService()


def get_logger():
    return log_service.get_logger()


def start_log_session():
    return log_service.start_new_session()


def info(msg: str):
    log_service.info(msg)


def debug(msg: str):
    log_service.debug(msg)


def warning(msg: str):
    log_service.warning(msg)


def error(msg: str):
    log_service.error(msg)


def exception(msg: str):
    log_service.exception(msg)
