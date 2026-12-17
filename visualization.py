import pygame
import math

from PidV1 import run_simulation
from simulation_statistics import run_statistics_screen
from simulation_statistics import calculate_statistics

pygame.init()

font = pygame.font.SysFont("Arial", 16)

def calculation_of_coordinates(current_x, current_y,
                     wheel_base,heading):
    heading=math.radians(heading)

    front_wheel_x=wheel_base*math.cos(heading)+current_x
    front_wheel_y = wheel_base *math.sin(heading)+current_y

    return front_wheel_x,front_wheel_y

def calculate_trajectory(result2,wheel_base):
    trajectory = []
    for i in result2:
        current_x = i.get("x")
        current_y = i.get("y")
        heading = i.get("heading")

        front_x, front_y = calculation_of_coordinates(
            current_x, current_y, wheel_base, heading)

        trajectory.append([front_x,front_y,current_x,current_y])

    return trajectory

def distance_between_points(trajectory):
    distances=[]
    for i in range(0, len(trajectory)-1):
        d=math.sqrt((trajectory[i+1][2]-trajectory[i][2])**2+((trajectory[i+1][3]-trajectory[i][3])**2))
        distances.append(d)

    return distances

def calculate_segment_distances(distances,traveled_distance):
    n=0
    if traveled_distance >= sum(distances):
        return 0,len(distances)

    for i in distances:
        if traveled_distance>=i:
            traveled_distance-=i
            n+=1
        else:
            return traveled_distance, n
    return 0, len(distances)

def calculate_interpolated_position(trajectory,traveled_distance,n,distances,result2):
    if n < len(distances):
        t = traveled_distance / distances[n]
        interpolated_x=trajectory[n][2]+(trajectory[n+1][2]-trajectory[n][2]) * t
        interpolated_y = trajectory[n][3] + (trajectory[n + 1][3] - trajectory[n][3]) * t
        interpolated_heading = result2[n]["heading"]+(result2[n+1]["heading"]-result2[n]["heading"]) * t
        interpolated_velocity = result2[n]["velocity"]+(result2[n+1]["velocity"]-result2[n]["velocity"]) * t

    else:
        interpolated_x=trajectory[-1][2]
        interpolated_y=trajectory[-1][3]
        interpolated_heading = result2[-1]["heading"]
        interpolated_velocity = result2[-1]["velocity"]

    return interpolated_x,interpolated_y,interpolated_heading, interpolated_velocity

def draw_coordinate_grid(screen):
    pygame.draw.line(screen, (230, 230, 235), (40, 400), (1160, 400), 3)
    pygame.draw.line(screen, (230, 230, 235), (600, 760), (600, 40), 3)

    for i in range(80, 1160, 40):
        y = 400
        pygame.draw.line(screen, (150, 155, 165), (i, y), (i, y + 10), 1)
    for i1 in range(80, 760, 40):
        x = 600
        pygame.draw.line(screen, (150, 155, 165), (x, i1), (x + 10, i1), 1)

    start = -26
    for i2 in range(80, 1160, 40):
        y = 400
        text = font.render(str(start), True, (200, 200, 210))
        screen.blit(text, (i2 - text.get_width() // 2, y + 10))
        start += 2

    start1 = 16
    for i3 in range(80, 760, 40):
        x = 600
        text = font.render(str(start1), True, (200, 200, 210))
        screen.blit(text, (x + 15, i3 - text.get_height() // 2))
        start1 -= 2

def run_visualization(screen,params):
    traveled_distance = 0
    clock = pygame.time.Clock()
    path_points = []

    screen1 = pygame.Surface((16, 8), pygame.SRCALPHA)
    back_button = pygame.Rect(40, 35, 55, 45)
    statistics_button1 = pygame.Rect(screen.get_width() - 50, screen.get_height() // 2 - 250, 40, 50)
    statistics_button2 = pygame.Rect( screen.get_width() - 320 - 50 ,screen.get_height() // 2 - 250,40,50)
    result2 = run_simulation(**params)

    wheel_base = params.get("wheel_base")
    target_x = params.get("target_x")
    target_y = params.get("target_y")
    dt=params.get("dt")

    trajectory = calculate_trajectory(result2, wheel_base)
    distances = distance_between_points(trajectory)

    simulation_finished = False
    statistics_open=False
    statistics = None
    running = True
    while running :
        screen.fill((20, 23, 30))
        screen1.fill((0, 0, 0, 0))

        draw_coordinate_grid(screen)

        dt1 = clock.tick(60)

        segment_distance, n = calculate_segment_distances(distances, traveled_distance)
        interpolated_x,interpolated_y,interpolated_heading,interpolated_velocity=calculate_interpolated_position(trajectory,
                                                        segment_distance, n, distances, result2)
        front_wheel_x,front_wheel_y=calculation_of_coordinates(interpolated_x, interpolated_y,
                               wheel_base, interpolated_heading)

        if n < len(distances):
            traveled_distance += interpolated_velocity * dt1 / 1000

        else:
            simulation_finished = True

        x, y = pygame.mouse.get_pos()
        if simulation_finished == True:
            if statistics_button1.collidepoint(x, y):
                pygame.draw.rect(screen, (37, 44, 56),statistics_button1, border_radius=10)
                pygame.draw.line(screen, (255, 255, 255), (statistics_button1.x + 12, statistics_button1.y + 25),
                                 (statistics_button1.x + 28, statistics_button1.y + 25), width=3)
                pygame.draw.line(screen, (255, 255, 255), (statistics_button1.x + 12, statistics_button1.y + 25),
                                 (statistics_button1.x + 20, statistics_button1.y + 17), width=3)
                pygame.draw.line(screen, (255, 255, 255), (statistics_button1.x + 12, statistics_button1.y + 25),
                                 (statistics_button1.x + 20, statistics_button1.y + 33), width=3)
            else:
                pygame.draw.rect(screen, (65, 75, 89), statistics_button1, border_radius=10)
                pygame.draw.line(screen, (255, 255, 255), (statistics_button1.x + 12, statistics_button1.y + 25),
                                 (statistics_button1.x + 28, statistics_button1.y + 25), width=3)
                pygame.draw.line(screen, (255, 255, 255), (statistics_button1.x + 12, statistics_button1.y + 25),
                                 (statistics_button1.x + 20, statistics_button1.y + 17), width=3)
                pygame.draw.line(screen, (255, 255, 255), (statistics_button1.x + 12, statistics_button1.y + 25),
                                 (statistics_button1.x + 20, statistics_button1.y + 33), width=3)

            if statistics_open == True:
                if statistics_button2.collidepoint(x, y):
                    pygame.draw.rect(screen, (37, 44, 56), statistics_button2, border_radius=10)
                    pygame.draw.line(screen, (255, 255, 255),
                                 (statistics_button2.x + 12, statistics_button2.y + 25),
                                 (statistics_button2.x + 28, statistics_button2.y + 25), width=3)
                    pygame.draw.line(screen, (255, 255, 255),
                                 (statistics_button2.x + 28, statistics_button2.y + 25),
                                 (statistics_button2.x + 20, statistics_button2.y + 17), width=3)
                    pygame.draw.line(screen, (255, 255, 255),
                                 (statistics_button2.x + 28, statistics_button2.y + 25),
                                 (statistics_button2.x + 20, statistics_button2.y + 33), width=3)
                else:
                    pygame.draw.rect(screen, (65, 75, 89), statistics_button2, border_radius=10)
                    pygame.draw.line(screen, (255, 255, 255),
                                 (statistics_button2.x + 12, statistics_button2.y + 25),
                                 (statistics_button2.x + 28, statistics_button2.y + 25), width=3)
                    pygame.draw.line(screen, (255, 255, 255),
                                         (statistics_button2.x + 28, statistics_button2.y + 25),
                                 (statistics_button2.x + 20, statistics_button2.y + 17), width=3)
                    pygame.draw.line(screen, (255, 255, 255),
                                      (statistics_button2.x + 28, statistics_button2.y + 25),
                                 (statistics_button2.x + 20, statistics_button2.y + 33), width=3)

        screen_rear_x = 600 + interpolated_x * 20
        screen_rear_y = 400 - interpolated_y * 20

        screen_front_x = 600 + front_wheel_x * 20
        screen_front_y = 400 - front_wheel_y * 20

        point=[screen_rear_x, screen_rear_y]

        if n < len(distances):
            path_points.append(point)

        if len(path_points) > 1 :
            pygame.draw.aalines(screen, (100, 125, 140), False, path_points)

        target_screen_rear_x = 600 + target_x * 20
        target_screen_rear_y = 400 - target_y * 20

        pygame.draw.circle(screen, (255, 80, 80), (target_screen_rear_x ,
                                                   target_screen_rear_y), 5)

        final_heading = math.radians(result2[-1]["heading"])
        front_target_x = target_x + wheel_base * math.cos(final_heading)
        front_target_y = target_y + wheel_base * math.sin(final_heading)

        target_screen_front_x = 600 + front_target_x * 20
        target_screen_front_y = 400 - front_target_y * 20
        pygame.draw.circle(screen, (80, 190, 220), (target_screen_front_x,
                                                   target_screen_front_y), 4)

        pygame.draw.line(screen, (80, 180, 210),(screen_rear_x , screen_rear_y),
                     (screen_front_x, screen_front_y), 3)

        pygame.draw.circle(screen, (35, 40, 50),
                       (screen_front_x, screen_front_y), 6)
        pygame.draw.circle(screen, (35, 40, 50),
                       (screen_rear_x, screen_rear_y), 6)

        pygame.draw.circle(screen, (180, 190, 205),
                       (screen_front_x, screen_front_y), 2)
        pygame.draw.circle(screen, (180, 190, 205),
                       (screen_rear_x, screen_rear_y), 2)

        steering_angle=interpolated_heading+90
        steering_angle=math.radians(steering_angle)
        steering_wheel_x1 = screen_front_x + 8 * math.cos(steering_angle)
        steering_wheel_y1 = screen_front_y - 8 * math.sin(steering_angle)

        steering_wheel_x2 = screen_front_x - 8 * math.cos(steering_angle)
        steering_wheel_y2 = screen_front_y + 8 * math.sin(steering_angle)

        steering_angle1 = interpolated_heading + 45
        steering_angle2 = interpolated_heading + 135
        steering_angle1 = math.radians(steering_angle1)
        steering_angle2 = math.radians(steering_angle2)
        steering_wheel_x3 = steering_wheel_x1 + 4 * math.cos(steering_angle2)
        steering_wheel_y3 = steering_wheel_y1 - 4 * math.sin(steering_angle2)

        steering_wheel_x4 = steering_wheel_x2 - 4 * math.cos(steering_angle1)
        steering_wheel_y4 = steering_wheel_y2 + 4 * math.sin(steering_angle1)

        pygame.draw.line(screen, (220, 225, 235), (steering_wheel_x1, steering_wheel_y1),
                     (steering_wheel_x3,steering_wheel_y3), 2)
        pygame.draw.line(screen, (220, 225, 235), ( steering_wheel_x2, steering_wheel_y2),
                     ( steering_wheel_x4, steering_wheel_y4), 2)

        pygame.draw.line(screen, (220, 225, 235), (steering_wheel_x1,   steering_wheel_y1),
                     (  steering_wheel_x2,   steering_wheel_y2), 2)

        seat_x=(screen_front_x-screen_rear_x)*0.5+screen_rear_x
        seat_y=(screen_front_y-screen_rear_y)*0.5+screen_rear_y

        points = [(0, 4),(2, 3),(5, 2),(10, 0),(13, 0),(15, 2),(16, 4),(15, 6),(12, 7),(9, 7),(5, 5),(2, 5)]
        pygame.draw.polygon(screen1, (220, 225, 235),points)

        surface1=pygame.transform.rotate(screen1, interpolated_heading+180)
        rect1=surface1.get_rect(center=(seat_x, seat_y))
        screen.blit(surface1, rect1)

        if back_button.collidepoint(x, y):
            pygame.draw.rect(screen, (37, 44, 56), back_button, border_radius=10)
            pygame.draw.line(screen, (255, 255, 255), (75, 57), (57, 57), width=3)
            pygame.draw.line(screen, (255, 255, 255), (57, 57), (65, 49), width=3)
            pygame.draw.line(screen, (255, 255, 255), (57, 57), (65, 65), width=3)
        else:
            pygame.draw.rect(screen, (65, 75, 89), back_button, border_radius=10)
            pygame.draw.line(screen, (225, 229, 236), (75, 57), (57, 57), width=3)
            pygame.draw.line(screen, (225, 229, 236), (57, 57), (65, 49), width=3)
            pygame.draw.line(screen, (225, 229, 236), (57, 57), (65, 65), width=3)

        if statistics_open == True and statistics != None :
            run_statistics_screen(screen, statistics)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if statistics_button1.collidepoint(event.pos) and  simulation_finished == True:
                    statistics_open = True
                    statistics= calculate_statistics(result2, dt)
                if statistics_button2.collidepoint(event.pos) and  statistics_open == True:
                    statistics_open = False

                if back_button.collidepoint(event.pos):
                    return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
