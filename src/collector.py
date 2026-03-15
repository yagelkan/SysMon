import psutil

def collect_information(interval):
    cpu_info = _collect_cpu_information(interval)


def _collect_cpu_information(interval):
    per_core_info = psutil.cpu_percent(interval, percpu=True)
    aggregate_info = sum(per_core_info) / len(per_core_info)

    return {
        "per_core_info": per_core_info,
        "aggregate_info": aggregate_info
    }

