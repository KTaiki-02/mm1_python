from mm1_python.customer import Customer
from mm1_python.server import Server


def test_server_idle_and_busy():
    server = Server()
    assert server.is_idle(0.0)

    c = Customer(customer_id=1, arrival_time=0.0)
    server.start_service(c, current_time=0.0, service_duration=5.0)
    assert not server.is_idle(2.0)
    assert server.is_idle(5.1)


def test_service_assignment():
    server = Server()
    c = Customer(customer_id=2, arrival_time=1.0)
    server.start_service(c, current_time=1.0, service_duration=3.0)

    assert c.service_start_time == 1.0
    assert c.service_end_time == 4.0
    assert server.current_customer == c
    assert server.busy_until == 4.0


def test_release_and_utilization():
    server = Server()
    c = Customer(customer_id=3, arrival_time=2.0)
    server.start_service(c, current_time=2.0, service_duration=4.0)
    server.release()

    assert server.current_customer is None
    assert server.utilization(total_time=10.0) == 0.4
