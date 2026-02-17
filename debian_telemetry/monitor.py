import time
import psutil
from datetime import datetime

def get_metrics():
  """
  Returns a dictionay with system metrics.
  -Timestamp
  -CPU percent
  -Memory percent
  -Battery status
  """

  cpu_percent = psutil.cpu_percent(interval=1)
  memory_percent = psutil.virtual_memory().percent
  battery = psutil.sensors_battery()
  
  if battery is not None:
    plugged = battery.power_plugged
    battery_status = f"{battery.percent}% {'(Plugged In)' if plugged else '(On Battery)'}"
  
  else:
    battery_status = "No battery info"

  timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

  return {
    "timestamp": timestamp,
    "cpu": cpu_percent,
    "memory": memory_percent,
    "battery": battery_status
  }
