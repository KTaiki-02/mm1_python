import os

import pandas as pd

from mm1_python.simulator import Simulator
from mm1_python.statistics import Statistics


def run_batch(
    arrival_rates: list[float],
    service_rate: float,
    max_customers: int,
    runs_per_rate: int = 5,
):
    results = []

    for arrival_rate in arrival_rates:
        for run in range(runs_per_rate):
            sim = Simulator(
                arrival_rate=arrival_rate,
                service_rate=service_rate,
                max_customers=max_customers,
            )
            sim.run()
            stats = Statistics(
                sim.customers, sim.server, sim.queue, sim.scheduler.current_time
            )
            summary = stats.summary()
            summary.update(
                {"arrival_rate": arrival_rate, "service_rate": service_rate, "run": run}
            )
            results.append(summary)
            log_dir = ".log/batch"
            os.makedirs(log_dir, exist_ok=True)

            filename = f"log_a{arrival_rate:.2f}_s{service_rate:.2f}_r{run}.json"
            sim.logger.save_to_json(os.path.join(log_dir, filename))
    return pd.DataFrame(results)
