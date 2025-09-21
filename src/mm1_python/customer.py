from dataclasses import dataclass
from typing import Optional

from utils.logger_set import get_logger

logger = get_logger(
    debug=False,
    filename=".log/sample.log",
)


@dataclass
class Customer:
    """顧客オブジェクト"""

    customer_id: int
    arrival_time: float
    service_start_time: Optional[float] = None
    service_end_time: Optional[float] = None

    def wait_time(self) -> Optional[float]:
        """待ち時間（サービス開始まで）"""
        if self.service_start_time is None:
            return None
        return self.service_start_time - self.arrival_time

    def service_time(self) -> Optional[float]:
        """サービス時間"""
        if self.service_start_time is None or self.service_end_time is None:
            return None
        return self.service_end_time - self.service_start_time

    def total_time_in_system(self) -> Optional[float]:
        """システム内滞在時間（待ち時間＋サービス時間）"""
        if self.service_end_time is None:
            return None
        return self.service_end_time - self.arrival_time

    def __repr__(self):
        return (
            f"Customer(id={self.customer_id}, arrival={self.arrival_time:.2f}, "
            f"start={self.service_start_time}, end={self.service_end_time})"
        )
