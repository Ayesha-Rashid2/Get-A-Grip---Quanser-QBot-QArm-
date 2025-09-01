ip_address = '172.17.42.73' # Enter your IP Address here
project_identifier = 'P3A' # Enter the project identifier i.e. P3A or P3B
#--------------------------------------------------------------------------------
import sys
sys.path.append('../')
from Common.hardware_project_library import *

hardware = True
QLabs = configure_environment(project_identifier, ip_address, hardware).QLabs
if project_identifier == 'P3A':
    arm = qarm(project_identifier,ip_address,QLabs,hardware)
    table = servo_table(ip_address,QLabs,None,hardware)
else:
    speed = 0.1 # in m/s
    bot = qbot(speed,ip_address,QLabs,project_identifier,hardware)
#--------------------------------------------------------------------------------
# STUDENT CODE BEGINS
#---------------------------------------------------------------------------------

def line_follow():
    bot.activate line_following_sensor()
    bot.activate_color_sensor()
    color = bot.read_color_sensor()

    print(color[1][0]

    while(color[1][0] < 150):

        try:
            print(color[1][0]
            color = bot.read_color_sensor()

        except:
            time.sleep(0.3)
            continue

        #Conditions for bot to keep going
        if bot.line_following_sensors() == [1,1]:
            bot.set_wheel_speed([0.03,0.03])

        elif bot.line_following_sensors() == [0,1]:
            time.sleep(0.05)
            bot.set.wheel_speed([0.03,0.01])

        elif bot.line_following_sensors() == [1,0]:
            time.sleep(0.05)
            bot.set_wheel_speed([0.01,0.03])


        bot.set_wheel_speed[0,0]
        time.sleep(5)

        bot.activate_ultrasonic_sensor()
        dist = bot.read_ultrasonic_sensor()

    while (dist < 0.6 and dist > 0.65):
        try:
            dist = bot.read_ultrasonic_sensor()
            print(dist)
        except:
            time.sleep(0.3)
            continue

        if bot.line_following_sensors() == [1,1]:
            bot.set_wheel_speed([0.03,0.03])

        elif bot.line_following_sensors() == [0,1]:
            time.sleep(0.05)
            bot.set_wheel_speed([0.03,0.01])

        elif bot.line_following_sensors() == [1,0]:
            time.sleep(0.05)
            bot.set_wheel_speed([0.01,0.03])

    bot.set_wheel_speed([0,0])
    time.sleep(5)
        

def main:
    line_follow()
    
                

        
            
            
            






#---------------------------------------------------------------------------------
# STUDENT CODE ENDS
#---------------------------------------------------------------------------------
    

    

