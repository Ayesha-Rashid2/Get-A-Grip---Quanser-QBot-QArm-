ip_address = 'localhost' # Enter your IP Address here
project_identifier = 'P3B' # Enter the project identifier i.e. P2A or P2B

# SERVO TABLE CONFIGURATION
short_tower_angle = 315 # enter the value in degrees for the identification tower 
tall_tower_angle = 90 # enter the value in degrees for the classification tower
drop_tube_angle = 180 # enter the value in degrees for the drop tube. clockwise rotation from zero degrees

# BIN CONFIGURATION
# Configuration for the colors for the bins and the lines leading to those bins.
# Note: The line leading up to the bin will be the same color as the bin 

bin1_offset = 0.15 # offset in meters 
bin1_color = [1,0,0] # e.g. [1,0,0] for red
bin1_metallic = False

bin2_offset = 0.17 #0.4
bin2_color = [0,1,0]
bin2_metallic = False

bin3_offset = 0.19 #0.3
bin3_color = [0,0,1]
bin3_metallic = False

bin4_offset = 0.21 #0.3
bin4_color = [1,0,1]
bin4_metallic = False
#--------------------------------------------------------------------------------
import sys
sys.path.append('../')
from Common.simulation_project_library import *

hardware = False
if project_identifier == 'P3A':
    table_configuration = [short_tower_angle,tall_tower_angle,drop_tube_angle]
    configuration_information = [table_configuration, None] # Configuring just the table
    QLabs = configure_environment(project_identifier, ip_address, hardware,configuration_information).QLabs
    table = servo_table(ip_address,QLabs,table_configuration,hardware)
    arm = qarm(project_identifier,ip_address,QLabs,hardware)
else:
    table_configuration = [short_tower_angle,tall_tower_angle,drop_tube_angle]
    bin_configuration = [[bin1_offset,bin2_offset,bin3_offset,bin4_offset],[bin1_color,bin2_color,bin3_color,bin4_color],[bin1_metallic,bin2_metallic, bin3_metallic,bin4_metallic]]
    configuration_information = [table_configuration, bin_configuration]
    QLabs = configure_environment(project_identifier, ip_address, hardware,configuration_information).QLabs
    table = servo_table(ip_address,QLabs,table_configuration,hardware)
    arm = qarm(project_identifier,ip_address,QLabs,hardware)
    bot = qbot(0.1,ip_address,QLabs,project_identifier,hardware)
    
#--------------------------------------------------------------------------------
# STUDENT CODE BEGINS
#---------------------------------------------------------------------------------
import random

#Dispenses a random container that depends on its num (ID)
def dispense_container(): #Written by Ayesha Rashid

    global bin_ID, mass
    num = random.randint(1,6)
    table.dispense_container(num,True)

    #stores information about each object depending on it's object ID (num)
    if num == 1:
        mass = 9.25
        material = "Plastic"
        contamination = "Clean"
        bin_ID = 3
        dispense = True
    elif num == 2:
        mass = 15
        material = "Metal"
        contamination = "Clean"
        bin_ID = 1
        dispense = True
    elif num == 3:
        mass = 10
        material = "Paper"
        contamination = "Clean"
        bin_ID = 2
        dispense = True
    elif num == 4:
        mass = 9.26
        material = "Plastic"
        contamination = "Dirty"
        bin_ID = 4
        dispense = True
    elif num == 5:
        mass = 15.01
        material = "Metal"
        contamination = "Dirty"
        bin_ID = 1
        dispense = True
    elif num == 6:
        mass = 10.01
        material = "Paper"
        contamination = "Dirty"
        bin_ID = 4
        dispense = True
    else:
        print("Program is not functional")
        dispense = False

    if dispense == True:
        #output confirmation message, and add the bin_ID of the object to the list of bin_ID
        print("Bottle has been dispensed with ID", num, "Deliver to Bin", bin_ID)
        bin_ID_list.append(bin_ID)

    return dispense


#function that places object onto the hopper mounted on the Q-Bot
def load_container(): #Written by Ayesha Rashid

   #Saving the "default" positions of the Q-arm
    gripper_position = [0.61,0,0.268]
    home_position = [0.406, 0.0, 0.483]
    load_position = [0.06, -0.57, 0.5] 

    #Move the arm to the home position
    arm.move_arm(home_position[0],home_position[1],home_position[2])

    #Move the arm to the gripping position
    arm.move_arm(gripper_position[0],gripper_position[1],gripper_position[2])
    time.sleep(1)
    
    #Grip the object
    arm.control_gripper(45)
    time.sleep(1)
    
    #Rotate to the left to avoid any collision
    arm.rotate_base(20)
    time.sleep(1)
    
    #Return the Q-Arm to the home position
    arm.move_arm(home_position[0],home_position[1],home_position[2])
    time.sleep(2)

    #Loading in hopper
    arm.move_arm(load_position[0],load_position[1],load_position[2])
    time.sleep(2)
    arm.control_gripper(-45)
    time.sleep(1)
    
    #Return back to base for next loading
    arm.move_arm(home_position[0],home_position[1],home_position[2])
    time.sleep(1)

#function that moves the Q-Bot to the designated bin depending on the object in the hopper
def transfer_container(): #Written by Ayesha Rashid

    #activate sensors
    bot.activate_line_following_sensor()
    bot.activate_color_sensor()
    bot.activate_ultrasonic_sensor()

    #run the conditional statements in the while loop until bot is at the right location for deposit
    not_at_bin_position = True
    
    while not_at_bin_position == True:
        #print(bot.read_ultrasonic_sensor())


        #If statements with conditions that stop the Q-bot when it is right beside desired bin 

        #If bot needs to deliver to red bin, and it is located in  the middle of the green line
        if bin_ID_list[0] == 1 and (bot.read_color_sensor()[0][0] == 1)  and (0.09 < bot.read_ultrasonic_sensor() < 0.095): #0.09 to 0.095
            bot.stop()
            print("Bot has stopped right beside red bin. Transfer complete!!")
            not_at_bin_position = False

        #If bot needs to deliver to green bin, and it is located in  the middle of the green line
        elif (bin_ID_list[0] == 2) and (bot.read_color_sensor()[0][1] == 1) and (0.045 < bot.read_ultrasonic_sensor() < 0.048): #0.095 < bot.read_ultrasonic_sensor() < 0.11
            bot.stop()
            print("Bot has stopped right beside green bin. Transfer complete!!")
            not_at_bin_position = False

        #If bot needs to deliver to blue bin, and it is located in  the middle of the green line
        elif (bin_ID_list[0] == 3) and (bot.read_color_sensor()[0][2] == 1) and (0.095 < bot.read_ultrasonic_sensor() < 0.1):
            bot.stop()
            print("Bot has stopped right beside blue bin. Transfer complete!!")
            not_at_bin_position = False

        #If bot needs to deliver to pink bin, and it is located in  the middle of the green line
        elif (bin_ID_list[0] == 4) and (bot.read_color_sensor()[0][0] == 1) and (bot.read_color_sensor()[0][2] == 1) and (0.093 < bot.read_ultrasonic_sensor() < 0.1): #end is 0.095
            bot.stop()
            print("bot has stopped right beside pink bin. Transfer complete!!")
            not_at_bin_position = False

        #Else, keep moving the q-bot until it's in the right position and correct bin has been found
        else:
            if (bot.line_following_sensors()[1] == 1):
                bot.forward_distance(0.01) #0.01

            elif bot.line_following_sensors()[1] == 0:
                bot.rotate(-1) 
    
    #turn off sensors 
    bot.deactivate_line_following_sensor()
    bot.deactivate_color_sensor()
    bot.deactivate_ultrasonic_sensor()

#Activates the actuator and dumps the contents of the hopper into the correct bin
def deposit_container(): #Written by Ayesha Rashid

    #Activate sensors
    bot.activate_linear_actuator()

    #Rotate the Q-bot slightly to make the deposit mechanism more accurate
    bot.rotate(-10)
    time.sleep(1)

    #Each bin has a different offset, thus, the hopper must carefully be adjusted for each case

    #If Q-bot is going to deposit at Red or Blue Bin
    if bin_ID_list[0] == 1 or bin_ID_list[0] == 3:
        for i in range(0,80,15):  #0, 80, 20, 15
            bot.rotate_hopper(i)

    #If Q-bot is going to deposit at Green bin     
    if bin_ID_list[0] == 2:
        for i in range(0,80,20):  #0, 80, 20, 15
            bot.rotate_hopper(i)
            time.sleep(0.5)

    #If Q-bot is going to deposit at Pink bin
    if bin_ID_list[0] == 4:
        for i in range(0,80,30):  #0, 80, 20, 15
            bot.rotate_hopper(i)
            time.sleep(0.2)
    
    #Rotate the Q-bot back to position before depositing
    time.sleep(1)
    bot.rotate(10)
    time.sleep(1)
    print("Deposit complete!!")

    #Deactivate sensors
    bot.deactivate_linear_actuator()

#return the Q-Bot to the home position after dumping the contents of the hopper
def return_home(): #Written by Ayesha Rashid

    #Activate sensors
    bot.activate_color_sensor()
    bot.activate_line_following_sensor()
    bot.activate_ultrasonic_sensor()



    #Defines the condition that will keep the while loop running
    not_at_home = True

    while not_at_home == True:

        #Defines the conditions that must hold when the q-bot is home
        if (1.45 < bot.position()[0] < 1.51) and (bot.read_color_sensor()[0] == [0,0,0]): #and (0.840 < bot.read_ultrasonic_sensor() < 0.85):

            print(bot.position())
            bot.stop()
            not_at_home = False
            print("Q-bot has reached home position!!")

        else:
            #keep moving the bot until bot has reached home 
            if (bot.line_following_sensors()[1] == 1):
                bot.forward_distance(0.01)

            elif bot.line_following_sensors()[1] == 0:
                bot.rotate(-1)
    

    #Deactivate sensors
    bot.deactivate_line_following_sensor()
    bot.deactivate_color_sensor()
    bot.deactivate_ultrasonic_sensor()



#Main function that utilizes all of the others, and creates a loop that is continous until the user terminates

def main(): #Written by Ayesha Rashid
    global bin_ID_list
    
    #Initialize an empty list that will store all of the bin_ID's of dispensed containers 
    bin_ID_list = []

    mass_counter = 0
    number_of_cycles_completed = 0

    #Initalize the condition for the program continue
    user_does_not_terminate = True

    #Dispense the first container with no conditions
    dispense_container()
    mass_counter += mass
    
    
    while user_does_not_terminate == True:
        #Rotate the bot for the loading phase
        bot.rotate(100)

        #If the q-bot has reached hom, and therefore completed a cycle, some angle ajustments must be there so that the q-bot's loading is still possible
        if number_of_cycles_completed >= 1:
            bot.rotate(-80)
            bot.forward_time(1.5)
            bot.rotate(80)

        for i in range(0, 3): #starts at index value 0 to index value 2
            print(bin_ID_list) #Shows the list of all the bin_ID's of dispensed container

            #if the dispensed container does not match the container currently loaded in the hopper
            if len(bin_ID_list) == 2 and bin_ID_list[i] != bin_ID_list[0] :

                print("One container has been placed and the second does not match up.")

                #this must be included before so that the index value does not cause an error
                #Break this loop to prevent an index error
                break
            
            #If the dispensed container matches (is equal to) the one that was already placed
            elif bin_ID_list[i] == bin_ID_list[0] and mass_counter < 90:
                mass_counter += mass
                load_container()
                time.sleep(1)
                dispense_container()
                time.sleep(1)

            #Two containers
            elif len(bin_ID_list) == 3 and bin_ID_list[i] != bin_ID_list[0]:
                print("Two containers have been placed and the third does not match up.")
 
            #At the end 
            else:
                print("Loading Complete!!")


        #Loading phase has been completed. Rotate the q-bot back to original state
        bot.rotate(-100)

        #Transfer the container(s)
        transfer_container()
        time.sleep(1)

        #Deposit the container(s)
        deposit_container()
        time.sleep(1)

        #Return the q-bot back to home position
        return_home()

        number_of_cycles_completed +=1 
        time.sleep(1)


        #Finds the index value of the last thing that was dispensed but not loaded
        last_value_index = len(bin_ID_list) - 1

        #Finds the physical bin_ID value of the last thing that was dispensed but not loaded
        last_value = bin_ID_list[last_value_index]

        #Reinitialize the list and mass_counter to make it empty and compatible with another cycle
        bin_ID_list = []
        mass_counter = 0

        #Append the already dispensed container as the first value of index 0 to the empty list
        bin_ID_list.append(last_value)

        
                


    

