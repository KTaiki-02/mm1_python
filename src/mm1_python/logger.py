from mm1_python.event import Event, EventType


class Logger:
    def __init__(self):
        self.events: list[dict] = []

    def log_event(self, event: Event, current_time: float, action: str):
        self.events.append({
            "time": current_time,
            "customer_id": event.customer_id,
            "event_type": event.event_type.name,
            "action": action
        })

    def log_custom(self, time: float, customer_id: int, label: str):
        self.events.append({
            "time": time,
            "customer_id": customer_id,
            "event_type": "CUSTOM",
            "action": label
        })

    def get_log(self) -> list[dict]:
        return self.events

    def print_log(self):
        for e in self.events:
            print(f"[{e['time']:.2f}] Customer {e['customer_id']} → {e['event_type']} ({e['action']})")
