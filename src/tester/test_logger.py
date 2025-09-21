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


def test_logger_save_csv(tmp_path):
    logger = Logger()
    e = Event(time=1.0, event_type=EventType.ARRIVAL, customer_id=0)
    logger.log_event(e, current_time=1.0, action="Arrived")

    file_path = tmp_path / "log.csv"
    logger.save_to_csv(str(file_path))

    assert file_path.exists()
    content = file_path.read_text()
    assert "ARRIVAL" in content
    assert "Arrived" in content


def test_logger_save_json(tmp_path):
    logger = Logger()
    e = Event(time=2.0, event_type=EventType.SERVICE_END, customer_id=1)
    logger.log_event(e, current_time=2.0, action="Finished")

    file_path = tmp_path / "log.json"
    logger.save_to_json(str(file_path))

    assert file_path.exists()
    content = file_path.read_text()
    assert '"event_type": "SERVICE_END"' in content
    assert '"action": "Finished"' in content
