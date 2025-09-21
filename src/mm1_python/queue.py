from collections import deque
from mm1_python.customer import Customer
from typing import List


class Queue:
    """FIFO待機列の管理"""
    def __init__(self):
        self._queue = deque()
        self.length_history: List[tuple[float, int]] = []

    def enqueue(self, customer: Customer, current_time: float):
        """顧客を待機列に追加"""
        self._queue.append(customer)
        self.length_history.append((current_time, len(self._queue)))

    def dequeue(self, current_time: float) -> Customer:
        """待機列から顧客を取り出す"""
        customer = self._queue.popleft()
        self.length_history.append((current_time, len(self._queue)))
        return customer

    def is_empty(self) -> bool:
        return len(self._queue) == 0

    def peek(self) -> Customer:
        """先頭の顧客を確認（取り出さない）"""
        return self._queue[0]

    def current_length(self) -> int:
        return len(self._queue)

    def average_length(self, total_time: float) -> float:
        """時間平均のキュー長を計算（単純な区間平均）"""
        if not self.length_history or total_time == 0:
            return 0.0

        # 区間ごとの長さ × 時間を積分して平均を出す
        area = 0.0
        for i in range(1, len(self.length_history)):
            t0, l0 = self.length_history[i - 1]
            t1, _ = self.length_history[i]
            area += l0 * (t1 - t0)

        # 最後の区間（シミュレーション終了まで）
        last_time, last_length = self.length_history[-1]
        area += last_length * (total_time - last_time)

        return area / total_time
