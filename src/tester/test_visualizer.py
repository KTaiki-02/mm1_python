from mm1_python.visualizer import Visualizer


def test_plot_queue_length():
    history = [(0.0, 0), (0.5, 1), (1.0, 0), (2.0, 0)]
    Visualizer.plot_queue_length(history, title="Test Queue Length")


def test_plot_event_timeline():
    events = [
        {"time": 0.0, "customer_id": 0, "event_type": "ARRIVAL", "action": "ARRIVAL"},
        {
            "time": 0.0,
            "customer_id": 0,
            "event_type": "SERVICE_END",
            "action": "SERVICE_START",
        },
        {
            "time": 1.0,
            "customer_id": 0,
            "event_type": "SERVICE_END",
            "action": "SERVICE_END",
        },
        {"time": 1.5, "customer_id": 1, "event_type": "ARRIVAL", "action": "ARRIVAL"},
        {
            "time": 2.0,
            "customer_id": 1,
            "event_type": "SERVICE_END",
            "action": "SERVICE_START",
        },
        {
            "time": 3.0,
            "customer_id": 1,
            "event_type": "SERVICE_END",
            "action": "SERVICE_END",
        },
    ]
    Visualizer.plot_event_timeline(events, title="Test Event Timeline")
