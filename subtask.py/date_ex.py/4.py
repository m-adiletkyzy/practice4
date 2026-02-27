#calculate two date difference in seconds.
import datetime

x = datetime.datetime(2024, 7,15)
y = datetime.datetime.today()

dif = y - x

print(dif.total_seconds())