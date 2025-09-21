import os

from mm1_python.simulator import Simulator
from mm1_python.visualizer import Visualizer


def main():
    log_dir = ".logs"
    os.makedirs(log_dir, exist_ok=True)

    sim = Simulator(arrival_rate=1.5, service_rate=1.0, max_customers=20)
    sim.run()

    # 統計出力
    print(sim.results())

    # ログ保存
    sim.logger.save_to_csv(os.path.join(log_dir, "log.csv"))
    sim.logger.save_to_json(os.path.join(log_dir, "log.json"))

    # 可視化
    Visualizer.plot_combined(sim.queue.length_history, sim.logger.get_log())


if __name__ == "__main__":
    main()
