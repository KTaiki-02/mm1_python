from mm1_python.simulator import Simulator


def test_simulator_basic_run():
    sim = Simulator(arrival_rate=1.0, service_rate=1.5, max_customers=10)
    sim.run()
    results = sim.results()

    assert results["total_time"] > 0
    assert 0 <= results["utilization"] <= 1
    assert results["avg_wait"] >= 0
    assert results["avg_service"] > 0
    assert results["avg_total"] >= results["avg_service"]
    assert results["avg_queue_length"] >= 0
