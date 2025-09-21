from mm1_python.event import Event, EventType
from mm1_python.scheduler import Scheduler


def test_add_and_next_event():
    sched = Scheduler()
    e1 = Event(time=5.0, event_type=EventType.ARRIVAL, customer_id=1)
    e2 = Event(time=3.0, event_type=EventType.ARRIVAL, customer_id=2)
    e3 = Event(time=4.0, event_type=EventType.ARRIVAL, customer_id=3)

    sched.add_event(e1)
    sched.add_event(e2)
    sched.add_event(e3)

    assert sched.queue_length() == 3
    assert sched.peek_time() == 3.0

    ev = sched.next_event()
    assert ev.customer_id == 2
    assert sched.current_time == 3.0

    ev = sched.next_event()
    assert ev.customer_id == 3
    assert sched.current_time == 4.0

    ev = sched.next_event()
    assert ev.customer_id == 1
    assert sched.current_time == 5.0

    assert not sched.has_next()


def test_empty_scheduler():
    sched = Scheduler()
    assert not sched.has_next()
    assert sched.peek_time() == float("inf")
