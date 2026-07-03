from playsound3 import playsound 
import time

hours = int(input("Enter hours: "))
minutes = int(input("Enter minutes: "))
seconds = int(input("Enter seconds: "))

tm = (hours * 3600) + (minutes * 60) + seconds

for i in range(tm, 0, -1):
    h = i // 3600
    m = (i % 3600) // 60
    s = i % 60
    print(f"{h:02}:{m:02}:{s:02}")
    time.sleep(1)

print("Wake up!")
playsound("S.mp3")