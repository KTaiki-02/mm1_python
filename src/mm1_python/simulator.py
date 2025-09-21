import random

from mm1_python.customer import Customer
from mm1_python.event import Event, EventType
from mm1_python.logger import Logger
from mm1_python.queue import Queue
from mm1_python.scheduler import Scheduler
from mm1_python.server import Server
from mm1_python.statistics import Statistics


class Simulator:
    def __init__(self, arrival_rate: float, service_rate: float, max_customers: int):
        self.arrival_rate = arrival_rate
        self.service_rate = service_rate
        self.max_customers = max_customers

        self.scheduler = Scheduler()
        self.server = Server()
        self.queue = Queue()
        self.logger = Logger()  # ← 追加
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
            event = Event(time=time, event_type=EventType.ARRIVAL, customer_id=i)
            self.scheduler.add_event(event)
            self.logger.log_event(event, time, "Scheduled ARRIVAL")  # ← ログ追加

    def run(self):
        self.initialize()
        while self.scheduler.has_next():
            event = self.scheduler.next_event()
            current_time = event.time
            customer = self.customers[event.customer_id]

            if event.event_type == EventType.ARRIVAL:
                self.logger.log_event(event, current_time, "ARRIVAL")
                if self.server.is_idle(current_time):
                    service_time = self.exponential(self.service_rate)
                    self.server.start_service(customer, current_time, service_time)
                    new_event = Event(
                        time=customer.service_end_time,
                        event_type=EventType.SERVICE_END,
                        customer_id=customer.customer_id,
                    )
                    self.scheduler.add_event(new_event)
                    self.logger.log_event(
                        new_event, customer.service_end_time, "SERVICE_START"
                    )
                else:
                    self.queue.enqueue(customer, current_time)
                    self.logger.log_custom(
                        current_time, customer.customer_id, "Enqueued"
                    )

            elif event.event_type == EventType.SERVICE_END:
                self.logger.log_event(event, current_time, "SERVICE_END")
                self.server.release()
                if not self.queue.is_empty():
                    next_customer = self.queue.dequeue(current_time)
                    service_time = self.exponential(self.service_rate)
                    self.server.start_service(next_customer, current_time, service_time)
                    new_event = Event(
                        time=next_customer.service_end_time,
                        event_type=EventType.SERVICE_END,
                        customer_id=next_customer.customer_id,
                    )
                    self.scheduler.add_event(new_event)
                    self.logger.log_event(
                        new_event, next_customer.service_end_time, "SERVICE_START"
                    )

    def results(self):
        stats = Statistics(
            self.customers, self.server, self.queue, self.scheduler.current_time
        )
        return stats.summary()

    def print_log(self):
        self.logger.print_log()
