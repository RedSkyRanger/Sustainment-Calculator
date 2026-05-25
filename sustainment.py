'''PSG_Sustainment'''

print("Hello, and welcome to your sustainment tracker and calculator")

print()
print("=============================================================")

'''Water Needed'''
print()
print(">First lets figur out how much water your Team is going to need for this operation")

print()
pax_count_str = input(">Tell me, how many SM's will need water:--- ")
days_training_str = input(">Tell me how many days will you need water for:--- ")
recomended_water_intack = 3
# Calculations moved after inputs are defined
total_water_needed = int(int(pax_count_str) * recomended_water_intack * int(days_training_str))
water_per_sm = int(recomended_water_intack * int(days_training_str))
gallons = (total_water_needed * 0.264)



print()
print("=============================================================")


'''MREs Needed'''
print()
print("Next, lets figur out how many MREs each SM should have in order to self sustain")

print()
mre_count_str = input("It is recomended that a SM should receive 3 MREs a day, but tell me how many MREs you want each SM to have a day:--- ")

print()
total_mres_needed = int(int(pax_count_str)*int(days_training_str)*int(mre_count_str))
total_boxs_needed = int(total_mres_needed/12)
mre_each = (int(mre_count_str)*int(days_training_str))

print()
print("=============================================================")


'''Ammo input'''
print()
print("Now lets figure out ammo allocation")

print()
rfl_man_count = int(input("How many Riflemen do you have?:--- "))
ammo_loose_556 = int(input("How much loose 5.56 ammo have you been allocated?:--- "))

saw_gunner_count = int(input("How many SAW gunners do you have?:---"))
ammo_link_556 = int(input("How much linked 5.56 ammo have you been allocated?:--- "))

gun_team_count = int(input("How many 240 gunners do you have?:--- "))
ammo_762 = int(input("How much linked 7.62 ammo have you been allocated?:--- "))


print()
print("=============================================================")

'''ammo calculations'''
print()
ammo_556_per_sm = 0
if rfl_man_count > 0:
    ammo_556_per_sm = ammo_loose_556 // rfl_man_count

saw_each = 0
if saw_gunner_count > 0:
    saw_each = ammo_link_556 // saw_gunner_count

gun_each = 0
if gun_team_count > 0:
    gun_each = ammo_762 // gun_team_count

print("=============================================================")


print()
print("Summery Report")

print()
print('Admin Section')
print("Total PAX count:>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>", pax_count_str)
print("Total days in the field:>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>", days_training_str)

print()
print("Water Section")
print("This is the total amout of water that is needed in liters:>>>>>>>>>>>>>>>>>>>>", total_water_needed )
print("This is the total amount in gallons:>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>", gallons)
print("This is the amount each SM needs in liters in order to self sustain:>>>>>>>>>>", water_per_sm )

print()
print("Food Section")
print("This is the total number of MREs needed:>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>", total_mres_needed)
print("This is the total number of boxs needed:>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>", total_boxs_needed)
print("This is the number of MREs each SM should have:>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>", mre_each)


print()
print("Ammo Section")
'''M4'''
if rfl_man_count > 0:
   print(f"This is how much each rifleman should get:>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>{ammo_556_per_sm}")
else:
    print("Cannot allocate loose 5.56 ammo due to no Riflemen")


'''SAW'''
if saw_gunner_count > 0:
   print(f"This is how much each SAW gunner should get:>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>{saw_each}")
else:
    print("Cannot allocate linked 5.56 ammo due to no SAW gunners")

'''240'''
if gun_team_count > 0:
   print(f"This is how much each 240 gunner should get:>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>{gun_each}")
else:
    print("Cannot allocate 7.62 ammo due to no 240 gunners")