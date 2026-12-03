import turtle
import random
import pygame

#Read road sfety tips from a file 
safety_file = open("road_safety.txt", "r")

safety_tips = []

for tip in safety_file: 
    if tip.strip() != "":
        safety_tips.append(tip.strip())

safety_file.close()

#sound
pygame.mixer.init()
tire_sound = pygame.mixer.Sound("SoundEffects/Car_Tire.mp3")
tire_sound.set_volume(1.0)

pygame.mixer.music.load("SoundEffects/Tokyo_Drift.mp3")
pygame.mixer.music.set_volume(0.3)

screen = turtle.Screen()

#scene images 
city_image = "city.gif" 
country_image = "country.gif"
desert_image = "desert.gif"

#register scene images 
screen.register_shape(city_image)
screen.register_shape(country_image)
screen.register_shape(desert_image)

#background turtles for city 
city_background1 = turtle.Turtle()
city_background1.shape(city_image)
city_background1.penup()
city_background1.speed(0)
city_background1.hideturtle()

city_background2 = turtle.Turtle()
city_background2.shape(city_image)
city_background2.penup()
city_background2.speed(0)
city_background2.hideturtle()

#background tutrles for countryside 
country_background1 = turtle.Turtle()
country_background1.shape(country_image)
country_background1.penup()
country_background1.speed(0)
country_background1.hideturtle()

country_background2 = turtle.Turtle()
country_background2.shape(country_image)
country_background2.penup()
country_background2.speed(0)
country_background2.hideturtle()

#background tutrle for desert 
desert_background1 = turtle.Turtle()
desert_background1.shape(desert_image)
desert_background1.penup()
desert_background1.speed(0)
desert_background1.hideturtle()

desert_background2 = turtle.Turtle()
desert_background2.shape(desert_image)
desert_background2.penup()
desert_background2.speed(0)
desert_background2.hideturtle()


#scene selection turtle
chooser = turtle.Turtle()
chooser.speed(0)
chooser.penup()
chooser.hideturtle()

#lives display turtle
liv = turtle.Turtle()
liv.speed(0)
liv.penup()
liv.hideturtle()
liv.pencolor("white")

# players lane position
lanes = [-150, -50, 50, 150]

# Image Loader
image_list = [
    "images/Audi_small.gif",
    "images/Car_small.gif",
    "images/Black_viper_small.gif",
    "images/Audi_small_flipped.gif",
    "images/Car_small_flipped.gif",
    "images/Black_viper_small_flipped.gif",
    "images/taxi_small_flipped.gif",
    "images/Police_small_flipped.gif",
    "images/Ambulance_small_flipped.gif"
]


#register CPU and player car images 
for img in image_list:
    screen.register_shape(img)
    print(f"Shape Registered: {img}")

#additional crash images 
dented_image = "images/dented.gif"
explosion_image = "images/explosion.gif"

screen.register_shape(dented_image)
screen.register_shape(explosion_image)

cpu_crash_images = ["images/taxi_crash.gif",
    "images/car_crash.gif",
    "images/ambulance_crash.gif",
    "images/black_viper_crash.gif"]

cpu_original_images = [image_list[6], image_list[4], image_list[8], image_list[5]]

#register cpu crash images 
for img in cpu_crash_images:
    screen.register_shape(img)
    
# CPU 1
cpu1 = turtle.Turtle()
cpu1.shape(image_list[6])
cpu1.penup()
cpu1.speed(0)
cpu1.goto(lanes[0],435)
cpu1.setheading(270)
cpu1.hideturtle()

# CPU 2
cpu2 = turtle.Turtle()
cpu2.shape(image_list[4])
cpu2.penup()
cpu2.speed(0)
cpu2.goto(lanes[1],635)
cpu2.setheading(270)
cpu2.hideturtle()


# CPU 3
cpu3 = turtle.Turtle()
cpu3.shape(image_list[8])
cpu3.penup()
cpu3.speed(0)
cpu3.goto(lanes[2],935)
cpu3.setheading(270)
cpu3.hideturtle()

# CPU 4
cpu4 = turtle.Turtle()
cpu4.shape(image_list[5])
cpu4.penup()
cpu4.speed(0)
cpu4.goto(lanes[3],625)
cpu4.setheading(270)
cpu4.hideturtle()

#----------------
#creating players 
#----------------


# Player 1
player1 = turtle.Turtle()
player1.shape(image_list[0])
player1.penup()
player1.goto(lanes[1], -300)
player1.setheading(90)
player1.hideturtle()

# Player 2
player2 = turtle.Turtle()
player2.shape(image_list[0])
player2.penup()
player2.goto(lanes[2], -175)
player2.setheading(90)
player2.hideturtle()

#Game Variables
game_started = False
cpus = [cpu1, cpu2, cpu3, cpu4]
cpu_respawning = [False, False, False, False]

#Background movement
height = 600 
background_speed = 20

#player lane positions 
p1_lane = 1
p2_lane = 2

#player lives 
p1_lives = 2
p2_lives = 2

#player active status
p1_active = True
p2_active = True 

#display player lives 
def update_liv():
    liv.clear()

    liv.goto(-350, 250)
    liv.write(f'PLAYER 1 LIVES: {p1_lives}', align="left", font=("Arial", 16, "bold"))

    liv.goto(100, 250)
    liv.write(f'PLAYER 2 LIVES: {p2_lives}', align="left", font=("Arial", 16, "bold"))

#scene selection screen
def show_scene_selection():

    chooser.goto(0, 150)
    chooser.write("CHOOSE YOUR SCENE", align="center", font=("Arial", 22, "bold"))
    
    chooser.goto(-250, 0)
    chooser.write("CITY", align="center", font=("Arial", 18, "bold"))

    chooser.goto(0, 0)
    chooser.write("COUNTRYSIDE", align="center", font=("Arial", 18, "bold"))

    chooser.goto(250, 0)
    chooser.write("DESERT", align="center", font=("Arial", 18, "bold"))

    chooser.goto(0, -100)
    chooser.write("Click a scene to begin", align="center", font=("Arial", 14, "normal"))



#selecting scene 
def select_scene(x, y):
    if game_started == False:
        if x < -130:
            start_scene("city")
        elif x < 130:
            start_scene("country")
        else: 
            start_scene("desert")

#starting game
def start_scene(scene):

    global game_started
    global background1
    global background2

    game_started = True 

    pygame.mixer.music.play(-1)

    #choose correct image list
    if scene == "city":
        #selected_image = city_image
        background1 = city_background1
        background2 = city_background2

    elif scene == "country":
        background1 = country_background1
        background2 = country_background2

    else: 
        background1 = desert_background1
        background2 = desert_background2

    #position the two images
    background1.goto(0, 0)
    background2.goto(0, height)

    #display background
    background1.showturtle()
    background2.showturtle()

    #clear slection screen
    chooser.clear()

    #display playes and CPU cars 
    cars = [player1, player2, cpu1, cpu2, cpu3, cpu4]  # include all active car turtles
    
    for car in cars:
        car.showturtle()

    #display player lives
    update_liv()

    #start CPU movement
    screen.ontimer(tick, 50)

    #start street animation
    screen.ontimer(animate_road, 50)

    print("start_scene ran")


#animating road movement
def animate_road():

    if game_started == True:

        #move both images down
        background1.goto(0, background1.ycor() - background_speed)
        background2.goto(0, background2.ycor() - background_speed)

        #move first image back above second
        if background1.ycor() < -height:
            background1.goto(0, background2.ycor() + height)

        if background2.ycor() < -height:
            background2.goto(0, background1.ycor() + height)

        #Repeat animation --calls itself
        screen.ontimer(animate_road, 50)

def respawn_cpu(index):
    cpu = cpus[index]

    if game_started == True:

        available_lanes = []

        #check wich lanes are clear 
        for lane in lanes:
            lane_is_clear =  True 

            for i in range(len(cpus)):
                if i != index:

                    other_cpu = cpus[i]

                    #check whether another CPU is too close
                    if abs(other_cpu.xcor() - lane) < 70 and abs(other_cpu.ycor() - 435) < 100:
                        lane_is_clear = False 
                    
            if lane_is_clear == True:
                available_lanes.append(lane)

        #if no lanes available, try again later 
        if len(available_lanes) == 0:

            if index == 0:
                screen.ontimer(respawn_cpu1, 500)
            elif index == 1:
                screen.ontimer(respawn_cpu2, 500)
            elif index == 2: 
                screen.ontimer(respawn_cpu3, 500)
            elif index == 3:
                screen.ontimer(respawn_cpu4, 500)

        else: 

            #restor original cpu image 
            cpu.shape(cpu_original_images[index])

            #choose a lane that is clear 
            chosen_lane = random.choice(available_lanes)
            cpu.goto(chosen_lane, 435)

            #show cpu and mark it as active 
            cpu.showturtle()
            cpu_respawning[index] = False 

        # #restor original CPU image
        # cpu.shape(cpu_original_images[index])

        # # Place at top of screen in a random lane while hidden
        # cpu.goto(lanes[random.randint(0, 3)], 435)

        # # Show car and mark this slot as active again
        # cpu.showturtle()

        # cpu_respawning[index] = False


#respwan functions for each CPU
def respawn_cpu1():
    respawn_cpu(0)

def respawn_cpu2():
    respawn_cpu(1)

def respawn_cpu3():
    respawn_cpu(2)

def respawn_cpu4():
    respawn_cpu(3)

#crash function for each cpu
def finish_cpu_crash1():
    finish_cpu_crash(0)

def finish_cpu_crash2():
    finish_cpu_crash(1)

def finish_cpu_crash3():
    finish_cpu_crash(2)

def finish_cpu_crash4():
    finish_cpu_crash(3)


#cpu crash animation 
def cpu_crash(index):
    cpu = cpus[index]

    #change to cpus unique crash image
    cpu.shape(cpu_crash_images[index])

    #stop cpu movement 
    cpu_respawning[index] = True

    #show crash image for half a second 
    if index == 0: 
        screen.ontimer(finish_cpu_crash1, 500)
    elif index == 1:
        screen.ontimer(finish_cpu_crash2, 500)
    elif index == 2:
        screen.ontimer(finish_cpu_crash3, 500)
    elif index == 3: 
        screen.ontimer(finish_cpu_crash4, 500)

def finish_cpu_crash(index):

    cpu = cpus[index] 

    #hide crahsed cpu 
    cpu.hideturtle()

    #wait before respawning 
    delay_ms = random.randint(500, 2000)

    if index == 0:
        screen.ontimer(respawn_cpu1, delay_ms)

    elif index == 1:
        screen.ontimer(respawn_cpu2, delay_ms)
    
    elif index == 2:
        screen.ontimer(respawn_cpu3, delay_ms)
    
    elif index == 3:
        screen.ontimer(respawn_cpu4, delay_ms)

#player crash function 
def player_crash(player_number):
    global p1_lives
    global p2_lives
    global p1_active 
    global p2_active 

    if player_number == 1:
        p1_lives -= 1

        if p1_lives == 1:

            #first crash 
            player1.shape(dented_image)
            print("Player 1 has 1 life remaining")

        elif p1_lives == 0: 

            #second crash 
            player1.shape(explosion_image)
            p1_active = False
            print("Player 1 is eliminated!")

    elif(player_number == 2):
        p2_lives -= 1

        if p2_lives == 1:

            #first crash 
            player2.shape(dented_image)
            print("Player 2 has 1 life remaining")

        elif p2_lives == 0: 

            #second crash 
            player2.shape(explosion_image)
            p2_active = False
            print("Player 2 is eliminated!")

    update_liv()

#collisions detection 
def check_collisions():

    for i in range(len(cpus)):
        cpu = cpus[i]

        if cpu_respawning[i] == False: 

            crashed = False

            #check player 1
            if p1_active == True: 
                if player1.distance(cpu) < 50:

                    player_crash(1)
                    crashed = True 

            #check player 2
            if crashed == False and p2_active == True: 
                if player2.distance(cpu) < 50:

                    player_crash(2)
                    crashed = True 

            #respawn CPU after collision 
            if crashed == True:
                cpu_crash(i)

def end_game():

    global game_started

    game_started = False 

    liv.clear()

    liv.goto(0, 200)
    liv.write("GAME OVER", align="center", font=("Arial", 26, "bold"))

    liv.goto(0, 160)
    liv.write("Both players have been eliminated!", align="center", font=("Arial", 14, "normal"))

    #display a random road safety tip 
    if len(safety_tips) > 0: 
        random_tip = random.choice(safety_tips)
    else:
        random_tip = "Always drive safely!"

    liv.goto(0, 100)
    liv.write("ROAD SAFETY TIP:", align="center", font=("Arial", 18, "bold"))

    liv.goto(0, 65)
    liv.write(random_tip, align="center", font=("Arial", 12, "normal"))

    print("GAME OVER")


# Inside tick():

def tick():
    if game_started == True:
        for i in range(len(cpus)):
            cpu = cpus[i]

            # Skip movement while this specific CPU car is waiting to respawn
            if not cpu_respawning[i]:
                cpu.forward(20)

                # Check if this car reached or passed the bottom threshold
                if cpu.ycor() <= -435:
                    cpu.hideturtle()
                    cpu_respawning[i] = True

                    delay_ms = random.randint(500, 2000)

                    # choose correct respawn function 
                    if i == 0:
                        screen.ontimer(respawn_cpu1, delay_ms)
                    elif(i == 1):
                        screen.ontimer(respawn_cpu2, delay_ms)
                    elif(i == 2):
                        screen.ontimer(respawn_cpu3, delay_ms)
                    elif(i == 3):
                        screen.ontimer(respawn_cpu4, delay_ms)

        #check for player collisions 
        check_collisions()

        #End game only when both players eliminated 
        if sum([p1_lives, p2_lives]) == 0: 
            end_game()

        else:

            # repeate animation
            screen.ontimer(tick, 50)

#player 1 controls
def p1_left():
    global p1_lane

    if game_started == True and p1_lane > 0 and p1_active == True:

        p1_lane -= 1
        player1.goto(lanes[p1_lane], player1.ycor())
        tire_sound.play()

def p1_right():
    global p1_lane

    if game_started == True and p1_lane < 3 and p1_active == True:
        p1_lane += 1
        player1.goto(lanes[p1_lane], player1.ycor())
        tire_sound.play()


#player 2 controls 
def p2_left():
    global p2_lane

    if game_started == True and p2_lane > 0 and p2_active == True:
        p2_lane -= 1
        player2.goto(lanes[p2_lane], player2.ycor())
        tire_sound.play()

def p2_right():
    global p2_lane

    if game_started == True and p2_lane < 3 and p2_active == True:
        p2_lane += 1
        player2.goto(lanes[p2_lane], player2.ycor())
        tire_sound.play()


#player 1 moving 
screen.onkey(p1_left, "a")
screen.onkey(p1_right, "s")

#player 2 moving 
screen.onkey(p2_left, "k")
screen.onkey(p2_right, "l")

#mouse control for scene selection 
screen.onclick(select_scene)

screen.listen()

#display opening screen 
show_scene_selection()

