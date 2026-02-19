import time
import psutil
import socket
from datetime import datetime

def get_network_status():
  stats = psutil.net_if_stats()
  io = psutil.net_io_counters()

  #Just doing the main interface first
  active_interfaces = [
    iface for iface, data in stats.items() if data.isup
  ]

  try:
    hostname = socket.gethostname()
    ip_address = socket.gethostbyname(hostname)
  except Exception:
    ip_address = None

  return {
    "interfaces_up": active_interfaces, 
    "ip_address": ip_address,
    "bytes_sent": io.bytes_sent,
    "bytes_recv": io.bytes_recv
  }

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
  network = get_network_status() 

  if battery is not None:
    plugged = battery.power_plugged
    battery_percent = battery.percent
  
  else:
    battery_percent = None
    plugged = None

  timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

  return {
    "timestamp": timestamp,
    "cpu": cpu_percent,
    "memory": memory_percent,
    "battery": battery_percent,
    "plugged": plugged,
    "network": network
  }
