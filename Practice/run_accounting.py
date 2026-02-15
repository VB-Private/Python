""" import os


new_file = "Expenses_October.csv"

script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir)

print(file_path) """
# --no-warn-script-location
import os
import subprocess
import watchdog.events
import watchdog.observers
import time


class Handler(watchdog.events.PatternMatchingEventHandler):
    def __init__(self):
        # Set the patterns for PatternMatchingEventHandler
        watchdog.events.PatternMatchingEventHandler.__init__(self, patterns=['*.csv'],
                                                             ignore_directories=True, case_sensitive=False)

    def on_created(self, event):
        csv_name = os.path.basename(event.src_path)
        print(csv_name)
        subprocess.run(["python", "accounting.py", f"{csv_name}"])

        # Event is created, you can process it now

    def on_modified(self, event):
        print("Watchdog received modified event - % s." % event.src_path)
        # Event is modified, you can process it now


if __name__ == "__main__":
    # Get the Practice folder path (where this script is located)
    src_path = os.path.dirname(os.path.abspath(__file__))
    event_handler = Handler()
    observer = watchdog.observers.Observer()
    observer.schedule(event_handler, path=src_path, recursive=True)
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()