import heapq
from typing import List
from mm1_python.event import Event


class Scheduler:
    """イベントスケジューラ（優先度付きキュー）"""
    def __init__(self):
        self._event_queue: List[Event] = []
        self.current_time: float = 0.0

    def add_event(self, event: Event):
        """イベントを追加"""
        heapq.heappush(self._event_queue, event)

    def next_event(self) -> Event:
        """次のイベントを取得（時刻更新）"""
        event = heapq.heappop(self._event_queue)
        self.current_time = event.time
        return event

    def has_next(self) -> bool:
        """イベントが残っているか"""
        return len(self._event_queue) > 0

    def peek_time(self) -> float:
        """次のイベントの時刻を確認（取り出さない）"""
        if not self._event_queue:
            return float("inf")
        return self._event_queue[0].time

    def queue_length(self) -> int:
        return len(self._event_queue)
