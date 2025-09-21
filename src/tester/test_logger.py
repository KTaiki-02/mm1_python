from mm1_python.event import Event, EventType
from mm1_python.logger import Logger


def test_logger_basic():
    logger = Logger()

    e1 = Event(time=0.0, event_type=EventType.ARRIVAL, customer_id=0)
    e2 = Event(time=1.0, event_type=EventType.SERVICE_END, customer_id=0)

    logger.log_event(e1, current_time=0.0, action="Arrived")
    logger.log_event(e2, current_time=1.0, action="Finished")

    log = logger.get_log()
    assert len(log) == 2
    assert log[0]["event_type"] == "ARRIVAL"
    assert log[1]["event_type"] == "SERVICE_END"
    assert log[0]["action"] == "Arrived"
    assert log[1]["action"] == "Finished"


def test_logger_custom():
    logger = Logger()
    logger.log_custom(time=2.5, customer_id=1, label="Dropped due to timeout")

    log = logger.get_log()
    assert len(log) == 1
    assert log[0]["event_type"] == "CUSTOM"
    assert log[0]["action"] == "Dropped due to timeout"
