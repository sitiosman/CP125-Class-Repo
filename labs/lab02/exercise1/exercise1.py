# Lab 02 Exercise 1: Mall Parking
import math

def time_to_minutes(hour , minute):
    return hour * 60 +_minute

def calculate_parking_fee(minutes):
    if minutes <= 15:
        return 0.0

    fee = 3.0

    if minutes > 60:
        extra_minutes = minutes - 60
        extra_hours = math.ceil(extra_minutes/60)
        fee += extra_hours * 2.0

        return min(fee,20.0)

    entry_mins = time_to_minutes(8,50)
    extra_mins = time_to_minutes(11,5)
    parked_mins = entry_mins - extra_mins
    parking_fee = calculate_parking_fee(parked_mins)



    

