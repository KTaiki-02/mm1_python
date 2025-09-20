from dataclasses import dataclass
from enum import Enum, auto
from typing import Optional

from utils.logger_set import get_logger

logger = get_logger(
    debug=False,
    filename=".log/sample.log",
)


class EventType(Enum):
    """イベントの種類を定義"""

    ARRIVAL = auto()  # 顧客の到着
    SERVICE_START = auto()  # サービス開始
    SERVICE_END = auto()  # サービス終了


@dataclass(order=True)
class Event:
    """イベントオブジェクト"""

    time: float  # イベント発生時刻（優先度付きキューで使う）
    event_type: EventType  # イベントの種類
    customer_id: int  # 対象となる顧客のID
    service_time: Optional[float] = None  # サービス時間（必要に応じて）

    def __repr__(self):
        return (
            f"Event(time={self.time:.2f}, type={self.event_type.name}, "
            f"customer_id={self.customer_id})"
        )


if __name__ == "__main__":
    logger = get_logger(name="event", debug=True, filename=".log/event.log")
    logger.info("this is event.py")
    logger.debug("debug message")
    
