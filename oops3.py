# # class student:
# #     grade=10
# #     print("Student grade is", grade)
# # ob=student()

# class vehicle:

#     def __init__(self, max_speed, mileage):
#         self.max_speed=max_speed
#         self.mileage= mileage

# v1 = vehicle(240, 18)

# v2=vehicle(6767, 67)

# print("V1 maxspeed and mileage- ", v1.max_speed, v1.mileage)

# print("V2 maxspeed and mileage- ", v2.max_speed, v2.mileage)

class parrot:
    species="bird"
    def __init__(self, name, age):
        self.name=name
        self.age=age
blu= parrot('blu',12)
woo= parrot('woo', 2)

print("Parrot one is- ",blu.name, blu.age )

print("Parrot 2 is- ", woo.name, woo.age)