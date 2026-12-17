import pygame

from visualization import run_visualization
from settings import run_settings

pygame.init()

screen = pygame.display.set_mode((1200, 800))
pygame.display.set_caption("PID V1")

title_font = pygame.font.SysFont("Arial", 48)
subtitle_font = pygame.font.SysFont("Arial", 18)
menu_font = pygame.font.SysFont("Arial", 28)
version_font = pygame.font.SysFont("Arial", 16)

title_text = title_font.render("PID CONTROLLER", True, (255, 255, 255))
subtitle_text = subtitle_font.render("STEERING SIMULATION", True, (142, 154, 170))
sim_btn_text = menu_font.render("Визуализация", True, (255, 255, 255))
pid_btn_text = menu_font.render("Параметры PID", True, (225, 229, 236))
exit_btn_text = menu_font.render("Выход", True, (205, 212, 221))
version_text = version_font.render("VERSION 1.0", True, (142, 154, 170))

pid_btn_text_hover = menu_font.render("Параметры PID", True, (255, 255, 255))
exit_btn_text_hover = menu_font.render("Выход", True, (255, 255, 255))

sim_button = pygame.Rect(420, 340, 400, 65)
pid_button = pygame.Rect(420, 425, 400, 65)
exit_button = pygame.Rect(420, 510, 400, 65)

sim_btn_text_rect = sim_btn_text.get_rect(center=sim_button.center)
pid_btn_text_rect = pid_btn_text.get_rect(center=pid_button.center)
exit_btn_text_rect = exit_btn_text.get_rect(center=exit_button.center)
version_text_rect = version_text.get_rect(bottomright=(1150, 770))
title_text_rect = title_text.get_rect(topleft=(50, 35))
subtitle_text_rect = subtitle_text.get_rect(topleft=(53, 95))
params= {
    "Kp": 0.9,
    "Ki": 0.01,
    "Kd":0.2 ,
    "max_steering_angle": 30,
    "max_velocity": 15 ,
    "target_x": 15,
    "target_y": 15,
    "current_x": 0,
    "current_y": 0,
    "heading": 0,
    "velocity": 2,
    "dt": 0.1,
    "wheel_base": 1.4,
    "acceleration": 2,
    "deceleration": 6,
    "steering_rate": 120,
    "steps": 10000
    }
clock = pygame.time.Clock()
running = True
while running:
    screen.fill((20, 23, 30))

    screen.blit(version_text, version_text_rect)
    screen.blit(title_text, title_text_rect)
    screen.blit(subtitle_text, subtitle_text_rect)

    x,y = pygame.mouse.get_pos()
    if sim_button.collidepoint(x, y):
        pygame.draw.rect(screen, (65, 125, 155), sim_button, border_radius=10)
    else:
        pygame.draw.rect(screen, (49, 95, 120), sim_button, border_radius=10)
    screen.blit(sim_btn_text, sim_btn_text_rect)

    if pid_button.collidepoint(x, y):
        pygame.draw.rect(screen, (65, 125, 155), pid_button, border_radius=10)
        screen.blit(pid_btn_text_hover, pid_btn_text_rect)
    else:
        pygame.draw.rect(screen, (37, 44, 56), pid_button, border_radius=10)
        pygame.draw.rect(screen, (75, 145, 173), pid_button, 2, border_radius=10)
        screen.blit(pid_btn_text,  pid_btn_text_rect)

    if exit_button.collidepoint(x, y):
        pygame.draw.rect(screen, (65, 125, 155), exit_button, border_radius=10)
        screen.blit(exit_btn_text_hover, exit_btn_text_rect)
    else:
        pygame.draw.rect(screen, (37, 44, 56), exit_button, border_radius=10)
        screen.blit(exit_btn_text, exit_btn_text_rect)

    pygame.display.flip()
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if sim_button.collidepoint(event.pos):
                run_visualization(screen,params)

            if pid_button.collidepoint(event.pos):
                run_settings(screen,params)

            if exit_button.collidepoint(event.pos):
                pygame.quit()
                raise SystemExit

        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

    clock.tick(60)