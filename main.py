from mm1_python.batch_runner import run_batch


def main():
    # log_dir = ".logs"
    # os.makedirs(log_dir, exist_ok=True)

    # sim = Simulator(arrival_rate=1.5, service_rate=1.0, max_customers=20)
    # sim.run()

    # # 統計出力
    # print(sim.results())

    # # ログ保存
    # sim.logger.save_to_csv(os.path.join(log_dir, "log.csv"))
    # sim.logger.save_to_json(os.path.join(log_dir, "log.json"))

    # # 可視化
    # Visualizer.plot_combined(sim.queue.length_history, sim.logger.get_log())

    arrival_rates = [0.5, 0.8, 1.0, 1.2, 1.5]
    df = run_batch(arrival_rates, service_rate=1.5, max_customers=50, runs_per_rate=3)

    print(df.groupby("arrival_rate")[["avg_wait", "avg_total", "utilization"]].mean())

    # 保存も可能
    df.to_csv(".logs/batch_results.csv", index=False)


if __name__ == "__main__":
    main()
