#drop microseconds from datetime.
import datetime

x = datetime.datetime.now()


print(f"{x.hour}:{x.minute}:{x.second}")