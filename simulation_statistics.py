import pygame

import math

def calculate_statistics(result2, dt):
    all_error= []
    for i in result2:
        current_error = i.get("error")
        all_error.append(abs(current_error))

    if len(all_error) == 0:
        raise ValueError("Список результатов симуляции пуст")

    average_error = sum(all_error) / len(all_error)
    max_error = max(all_error)
    final_error = all_error[-1]

    all_segments = []
    for i, v in enumerate(result2[:-1]):
        start_x = v.get("x")
        start_y = v.get("y")
        final_x = result2[i + 1].get("x")
        final_y = result2[i + 1].get("y")

        segment_length = math.sqrt((final_x - start_x) ** 2 + (final_y - start_y) ** 2)
        all_segments.append(segment_length)

    sum_segments = sum(all_segments)

    steps  = result2[-1].get("step")
    time=dt*steps
    statistics = {"average_error": average_error,
                  "max_error": max_error,
            "final_error": final_error,
            "distance": sum_segments,
            "steps": steps,
            "time": time
        }
    return statistics

def run_statistics_screen(screen, statistics):
    title_font = pygame.font.SysFont("Arial", 28)
    value_font = pygame.font.SysFont("Arial", 24)
    label_font = pygame.font.SysFont("Arial", 22)

    average_error = round(statistics["average_error"], 2)
    max_error = round(statistics["max_error"],2)
    final_error = round(statistics["final_error"],2)
    distance = round(statistics["distance"],2)
    steps = statistics["steps"]
    time = round(statistics["time"],2)

    statistics_desk= pygame.Rect(screen.get_width() - 320 - 10, 30, 320, 660)

    title_text = title_font.render("Статистика", True, (255, 255, 255))

    accuracy_subtitle = value_font.render("Точность управления", True, (85, 185, 213))
    movement_subtitle = value_font.render("Движение", True, (85, 185, 213))

    avg_error_label = label_font.render("Средняя ошибка", True, (170, 181, 197))
    final_error_label = label_font.render("Финальная ошибка", True, (170, 181, 197))
    max_error_label = label_font.render("Максимальная ошибка", True, (170, 181, 197))
    steps_label = label_font.render("Количество шагов", True, (170, 181, 197))
    time_label = label_font.render("Время симуляции", True, (170, 181, 197))
    distance_label = label_font.render("Пройденное расстояние", True, (170, 181, 197))

    avg_error_value = value_font.render(f"{average_error} градусов", True, (241, 244, 248))
    final_error_value = value_font.render(f"{final_error} градусов", True, (241, 244, 248))
    max_error_value = value_font.render(f"{max_error} градусов", True, (241, 244, 248))
    distance_value = value_font.render(f"{distance} м", True, (241, 244, 248))
    steps_value = value_font.render(str(steps), True, (241, 244, 248))
    time_value = value_font.render(f"{time:.2f} c", True, (241, 244, 248))

    pygame.draw.rect(screen, (30, 34, 43), statistics_desk)

    screen.blit(title_text, (statistics_desk.x + 20, statistics_desk.y + 20))
    screen.blit(accuracy_subtitle, (statistics_desk.x + 20, statistics_desk.y + 80))
    screen.blit(movement_subtitle, (statistics_desk.x + 20, statistics_desk.y + 360))

    screen.blit(avg_error_label, (statistics_desk.x + 20, statistics_desk.y + 120))
    screen.blit(avg_error_value, (statistics_desk.x + 20, statistics_desk.y + 150))
    screen.blit(max_error_label, (statistics_desk.x + 20, statistics_desk.y + 190))
    screen.blit(max_error_value, (statistics_desk.x + 20, statistics_desk.y + 220))
    screen.blit(final_error_label, (statistics_desk.x + 20, statistics_desk.y + 260))
    screen.blit(final_error_value, (statistics_desk.x + 20, statistics_desk.y + 290))
    screen.blit(steps_label, (statistics_desk.x + 20, statistics_desk.y + 400))
    screen.blit(steps_value, (statistics_desk.x + 20, statistics_desk.y + 430))
    screen.blit(time_label, (statistics_desk.x + 20, statistics_desk.y + 470))
    screen.blit(time_value, (statistics_desk.x + 20, statistics_desk.y + 500))
    screen.blit(distance_label, (statistics_desk.x + 20, statistics_desk.y + 540))
    screen.blit(distance_value, (statistics_desk.x + 20, statistics_desk.y + 570))

    pygame.draw.line(screen,(65, 75, 91),(statistics_desk.x + 20, statistics_desk.y + 110),
                     (statistics_desk.right - 20, statistics_desk.y + 110),1)

    pygame.draw.line(screen, (65, 75, 91), (statistics_desk.x + 20, statistics_desk.y + 390),
                     (statistics_desk.right - 20, statistics_desk.y + 390), 1)
