from mm1_python.scheduler import Scheduler
from mm1_python.server import Server
from mm1_python.queue import Queue
from mm1_python.customer import Customer
from mm1_python.event import Event, EventType
import random


class Simulator:
    def __init__(self, arrival_rate: float, service_rate: float, max_customers: int):
        self.arrival_rate = arrival_rate
        self.service_rate = service_rate
        self.max_customers = max_customers

        self.scheduler = Scheduler()
        self.server = Server()
        self.queue = Queue()
        self.customers: list[Customer] = []

    def exponential(self, rate: float) -> float:
        return random.expovariate(rate)

    def initialize(self):
        time = 0.0
        for i in range(self.max_customers):
            inter_arrival = self.exponential(self.arrival_rate)
            time += inter_arrival
            customer = Customer(customer_id=i, arrival_time=time)
            self.customers.append(customer)
            self.scheduler.add_event(Event(time=time, event_type=EventType.ARRIVAL, customer_id=i))

    def run(self):
        self.initialize()
        while self.scheduler.has_next():
            event = self.scheduler.next_event()
            current_time = event.time
            customer = self.customers[event.customer_id]

            if event.event_type == EventType.ARRIVAL:
                if self.server.is_idle(current_time):
                    service_time = self.exponential(self.service_rate)
                    self.server.start_service(customer, current_time, service_time)
                    self.scheduler.add_event(Event(time=customer.service_end_time,
                                                   event_type=EventType.SERVICE_END,
                                                   customer_id=customer.customer_id))
                else:
                    self.queue.enqueue(customer, current_time)

            elif event.event_type == EventType.SERVICE_END:
                self.server.release()
                if not self.queue.is_empty():
                    next_customer = self.queue.dequeue(current_time)
                    service_time = self.exponential(self.service_rate)
                    self.server.start_service(next_customer, current_time, service_time)
                    self.scheduler.add_event(Event(time=next_customer.service_end_time,
                                                   event_type=EventType.SERVICE_END,
                                                   customer_id=next_customer.customer_id))

    def results(self):
        total_time = self.scheduler.current_time
        avg_wait = sum(c.wait_time() or 0 for c in self.customers) / len(self.customers)
        avg_service = sum(c.service_time() or 0 for c in self.customers) / len(self.customers)
        avg_total = sum(c.total_time_in_system() or 0 for c in self.customers) / len(self.customers)
        utilization = self.server.utilization(total_time)
        avg_queue_length = self.queue.average_length(total_time)

        return {
            "total_time": total_time,
            "avg_wait": avg_wait,
            "avg_service": avg_service,
            "avg_total": avg_total,
            "utilization": utilization,
            "avg_queue_length": avg_queue_length,
        }
