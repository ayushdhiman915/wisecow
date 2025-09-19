import psutil, logging

logging.basicConfig(filename="health.log", level=logging.INFO)

if psutil.cpu_percent() > 80:
    logging.warning("High CPU usage!")
if psutil.virtual_memory().percent > 80:
    logging.warning("High Memory usage!")
if psutil.disk_usage('/').percent > 80:
    logging.warning("Low Disk Space!")
