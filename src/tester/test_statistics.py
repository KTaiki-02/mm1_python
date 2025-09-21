from mm1_python.customer import Customer
from mm1_python.queue import Queue
from mm1_python.server import Server
from mm1_python.statistics import Statistics


def test_statistics_summary():
    # 顧客を作成
    c1 = Customer(customer_id=0, arrival_time=0.0)
    c1.service_start_time = 0.0
    c1.service_end_time = 1.0

    c2 = Customer(customer_id=1, arrival_time=0.5)
    c2.service_start_time = 1.0
    c2.service_end_time = 2.0

    customers = [c1, c2]

    # サーバーの稼働時間
    server = Server()
    server.total_busy_time = 2.0

    # キュー履歴
    queue = Queue()
    queue.length_history = [(0.0, 0), (0.5, 1), (1.0, 0), (2.0, 0)]

    stats = Statistics(customers, server, queue, total_time=2.0)
    summary = stats.summary()

    assert abs(summary["avg_wait"] - 0.25) < 0.01
    assert abs(summary["avg_service"] - 1.0) < 0.01
    assert abs(summary["avg_total"] - 1.25) < 0.01
    assert abs(summary["utilization"] - 1.0) < 0.01
    assert abs(summary["avg_queue_length"] - 0.25) < 0.01
