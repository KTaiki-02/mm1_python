from mm1_python.event import Event, EventType


def test_event_creation():
    event = Event(time=10.5, event_type=EventType.ARRIVAL, customer_id=1)
    assert event.time == 10.5
    assert event.event_type == EventType.ARRIVAL
    assert event.customer_id == 1
    assert event.service_time is None


def test_event_ordering():
    e1 = Event(time=5.0, event_type=EventType.ARRIVAL, customer_id=1)
    e2 = Event(time=10.0, event_type=EventType.SERVICE_START, customer_id=2)
    e3 = Event(time=7.5, event_type=EventType.SERVICE_END, customer_id=3)

    event_list = [e2, e3, e1]
    sorted_events = sorted(event_list)

    assert sorted_events[0] == e1
    assert sorted_events[1] == e3
    assert sorted_events[2] == e2


def test_event_repr():
    event = Event(time=12.3456, event_type=EventType.SERVICE_END, customer_id=42)
    repr_str = repr(event)
    assert "Event(time=12.35" in repr_str  # 丸められていることを確認
    assert "type=SERVICE_END" in repr_str
    assert "customer_id=42" in repr_str
