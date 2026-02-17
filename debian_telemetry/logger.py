LOG_FILE = "telemetry.log"

def log_metrics(metrics, file_path=LOG_FILE):
  """
  Appends metrics dictionary to a log file.
  Also prints to terminal.
  """

  line = f"[{metrics['timestamp']}] CPU: {metrics['cpu']}% | Memory: {metrics['memory']}% | Battery: {metrics['battery']}\n"

  #Append to log file
  with open(file_path, "a") as f:
    f.write(line)

  #Also print to terminal
  print(line, end="")
