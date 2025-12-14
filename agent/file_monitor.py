import os
import time

WATCH_DIR = os.path.expanduser("~/Documents")

def check_file_activity():
    files = os.listdir(WATCH_DIR)
    return {
        "type": "file",
        "count": len(files),
        "signal": "file_enumeration"
    }

if __name__ == "__main__":
    while True:
        print(check_file_activity())
        time.sleep(10)
