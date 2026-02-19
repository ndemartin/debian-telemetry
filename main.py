from debian_telemetry.monitor import get_metrics
from debian_telemetry.logger import log_metrics
import time

def main():
  while True:
    metrics = get_metrics()
    log_metrics(metrics)
    time.sleep(4) #wait 4 seconds between iterations

if __name__ == "__main__":
  main()

