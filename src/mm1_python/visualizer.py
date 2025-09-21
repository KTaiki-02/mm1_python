import matplotlib.pyplot as plt


class Visualizer:
    @staticmethod
    def plot_queue_length(
        length_history: list[tuple[float, int]], title="Queue Length Over Time"
    ):
        times = [t for t, _ in length_history]
        lengths = [l for _, l in length_history]

        plt.figure(figsize=(10, 4))
        plt.step(times, lengths, where="post", label="Queue Length")
        plt.xlabel("Time")
        plt.ylabel("Queue Length")
        plt.title(title)
        plt.grid(True)
        plt.legend()
        plt.tight_layout()
        plt.show()

    @staticmethod
    def plot_event_timeline(events: list[dict], title="Event Timeline"):
        arrival_times = [e["time"] for e in events if e["event_type"] == "ARRIVAL"]
        service_starts = [e["time"] for e in events if e["action"] == "SERVICE_START"]
        service_ends = [e["time"] for e in events if e["event_type"] == "SERVICE_END"]

        plt.figure(figsize=(10, 4))
        plt.scatter(
            arrival_times,
            [1] * len(arrival_times),
            label="Arrival",
            marker="o",
            color="blue",
        )
        plt.scatter(
            service_starts,
            [2] * len(service_starts),
            label="Service Start",
            marker=">",
            color="green",
        )
        plt.scatter(
            service_ends,
            [3] * len(service_ends),
            label="Service End",
            marker="x",
            color="red",
        )

        plt.yticks([1, 2, 3], ["Arrival", "Start", "End"])
        plt.xlabel("Time")
        plt.title(title)
        plt.grid(True)
        plt.legend()
        plt.tight_layout()
        plt.show()

    @staticmethod
    def plot_combined(
        queue_history: list[tuple[float, int]],
        events: list[dict],
        title="Simulation Overview",
    ):
        fig, axs = plt.subplots(2, 1, figsize=(10, 6), sharex=True)

        # Queue Length
        times = [t for t, _ in queue_history]
        lengths = [l for _, l in queue_history]
        axs[0].step(times, lengths, where="post", label="Queue Length", color="purple")
        axs[0].set_ylabel("Queue Length")
        axs[0].legend()
        axs[0].grid(True)

        # Event Timeline
        arrival = [e["time"] for e in events if e["event_type"] == "ARRIVAL"]
        start = [e["time"] for e in events if e["action"] == "SERVICE_START"]
        end = [e["time"] for e in events if e["event_type"] == "SERVICE_END"]

        axs[1].scatter(
            arrival, [1] * len(arrival), label="Arrival", marker="o", color="blue"
        )
        axs[1].scatter(
            start, [2] * len(start), label="Start", marker=">", color="green"
        )
        axs[1].scatter(end, [3] * len(end), label="End", marker="x", color="red")
        axs[1].set_yticks([1, 2, 3])
        axs[1].set_yticklabels(["Arrival", "Start", "End"])
        axs[1].set_xlabel("Time")
        axs[1].legend()
        axs[1].grid(True)

        fig.suptitle(title)
        plt.tight_layout()
        plt.show()
