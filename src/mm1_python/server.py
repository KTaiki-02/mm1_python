from typing import Optional

from mm1_python.customer import Customer
from utils.logger_set import get_logger

logger = get_logger(
    debug=False,
    filename=".log/sample.log",
)


class Server:
    """単一サーバーの状態管理"""

    def __init__(self):
        self.current_customer: Optional[Customer] = None
        self.busy_until: Optional[float] = None
        self.total_busy_time: float = 0.0

    def is_idle(self, current_time: float) -> bool:
        """現在時刻においてサーバーが空いているか"""
        return self.busy_until is None or current_time >= self.busy_until

    def start_service(
        self, customer: Customer, current_time: float, service_duration: float
    ):
        """顧客のサービスを開始"""
        customer.service_start_time = current_time
        customer.service_end_time = current_time + service_duration
        self.current_customer = customer
        self.busy_until = customer.service_end_time
        self.total_busy_time += service_duration

    def release(self):
        """現在の顧客を解放"""
        self.current_customer = None

    def utilization(self, total_time: float) -> float:
        """サーバーの稼働率"""
        if total_time == 0:
            return 0.0
        return self.total_busy_time / total_time
