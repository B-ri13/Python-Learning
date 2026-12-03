# If a runner runs 10 miles in 30 minutes and 30 seconds,
# What is their average speed in kilometers per hour?
# (Tip: 1 mile = 1.6 km)



miles = 10
minutes = 30
seconds = 30

distance_km = miles * 1.6
time_hours = (minutes * 60 + seconds) / 3600

average_speed = distance_km / time_hours

print("Average speed:", round(average_speed, 2), "km/h")