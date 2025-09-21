from mm1_python.customer import Customer
from mm1_python.queue import Queue


def test_enqueue_and_dequeue():
    q = Queue()
    c1 = Customer(customer_id=1, arrival_time=0.0)
    c2 = Customer(customer_id=2, arrival_time=1.0)

    q.enqueue(c1, current_time=0.0)
    q.enqueue(c2, current_time=1.0)

    assert q.current_length() == 2
    assert not q.is_empty()
    assert q.peek() == c1

    removed = q.dequeue(current_time=2.0)
    assert removed == c1
    assert q.current_length() == 1


def test_average_length():
    q = Queue()
    c1 = Customer(customer_id=1, arrival_time=0.0)
    c2 = Customer(customer_id=2, arrival_time=1.0)

    q.enqueue(c1, current_time=0.0)
    q.enqueue(c2, current_time=1.0)
    q.dequeue(current_time=3.0)
    q.dequeue(current_time=5.0)

    avg = q.average_length(total_time=6.0)
    assert abs(avg - 1.166) < 0.01
