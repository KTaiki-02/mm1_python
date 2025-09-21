from queue import Queue

import numpy as np

from mm1_python.customer import Customer
from mm1_python.server import Server


class Statistics:
    def __init__(
        self, customers: list[Customer], server: Server, queue: Queue, total_time: float
    ):
        self.customers = customers
        self.server = server
        self.queue = queue
        self.total_time = total_time

    def average_wait_time(self) -> float:
        return sum(c.wait_time() or 0 for c in self.customers) / len(self.customers)

    def average_service_time(self) -> float:
        return sum(c.service_time() or 0 for c in self.customers) / len(self.customers)

    def average_total_time(self) -> float:
        return sum(c.total_time_in_system() or 0 for c in self.customers) / len(
            self.customers
        )

    def utilization(self) -> float:
        return self.server.utilization(self.total_time)

    def average_queue_length(self) -> float:
        return self.queue.average_length(self.total_time)

    def wait_time_cv(self) -> float:
        waits = [c.wait_time() or 0 for c in self.customers]
        if len(waits) < 2:
            return 0.0
        mean = np.mean(waits)
        if mean < 1e-8:
            return 0.0
        return float(np.std(waits)) / mean

    def summary(self) -> dict:
        return {
            "total_time": self.total_time,
            "avg_wait": self.average_wait_time(),
            "avg_service": self.average_service_time(),
            "avg_total": self.average_total_time(),
            "utilization": self.utilization(),
            "avg_queue_length": self.average_queue_length(),
        }
