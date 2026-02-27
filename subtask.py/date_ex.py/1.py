#subtract five days from current date.
import datetime

x = datetime.datetime.now()


print(x - datetime.timedelta(days=5))