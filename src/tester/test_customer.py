from mm1_python.customer import Customer


def test_customer_initialization():
    c = Customer(customer_id=1, arrival_time=5.0)
    assert c.customer_id == 1
    assert c.arrival_time == 5.0
    assert c.service_start_time is None
    assert c.service_end_time is None


def test_wait_time():
    c = Customer(customer_id=2, arrival_time=3.0, service_start_time=5.0)
    assert c.wait_time() == 2.0


def test_service_time():
    c = Customer(
        customer_id=3, arrival_time=2.0, service_start_time=4.0, service_end_time=7.0
    )
    assert c.service_time() == 3.0


def test_total_time_in_system():
    c = Customer(
        customer_id=4, arrival_time=1.0, service_start_time=2.0, service_end_time=6.0
    )
    assert c.total_time_in_system() == 5.0


def test_incomplete_times():
    c = Customer(customer_id=5, arrival_time=0.0)
    assert c.wait_time() is None
    assert c.service_time() is None
    assert c.total_time_in_system() is None
