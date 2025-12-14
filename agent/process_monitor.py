import psutil
from time import sleep

def collect_process_events():
    events = []
    for p in psutil.process_iter(['pid','name','cpu_percent']):
        try:
            if p.info['cpu_percent'] > 50:
                events.append({
                    "type": "process",
                    "pid": p.info['pid'],
                    "name": p.info['name'],
                    "signal": "high_cpu"
                })
        except:
            pass
    return events

if __name__ == "__main__":
    while True:
        print(collect_process_events())
        sleep(5)
