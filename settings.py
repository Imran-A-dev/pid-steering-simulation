import pygame

def run_settings(screen, params):
    edit_values = {}
    for key,value in params.items():
        edit_values[key] = str(value)

    menu_font = pygame.font.SysFont("Arial", 24)
    error_font = pygame.font.SysFont("Arial", 18)
    error_text = ""
    save_button_text = menu_font.render("Сохранить изменения", True, (225, 229, 236))
    save_button_hover_text = menu_font.render("Сохранить изменения", True, (255, 255, 255))
    save_button = pygame.Rect(850, 710, 240, 50)
    save_button_text_rect = save_button_text.get_rect(center=save_button.center)
    back_button = pygame.Rect(40, 35, 55, 45)

    greater_than_zero=("steps", "dt", "deceleration", "wheel_base", "max_velocity")
    clock = pygame.time.Clock()

    active_field = None
    running = True
    while running:
        screen.fill((20, 23, 30))

        x = 60
        y = 100
        all_field={}
        for key, value in edit_values.items():
            key_label = menu_font.render(f"{key}", True, (225, 229, 236))
            value_text = menu_font.render(f"{value}", True, (225, 229, 236))
            field = pygame.Rect(x, y + 28, 180, 36)
            pygame.draw.rect(screen, (37, 44, 56),  field, border_radius=6)
            pygame.draw.rect(screen, (75, 145, 173), field, 2, border_radius=6)

            if key == active_field:
                text_width = menu_font.size(edit_values[key])[0]
                pygame.draw.line(screen, (225, 229, 236), (x + 10 + text_width, y + 33),
                                 (x + 10 + text_width, y + 33 + 25), width=1)

            screen.blit(key_label, (x, y))
            screen.blit(value_text, (x + 10, y + 33))
            all_field[key] = field
            y+=60
            if y >= 640:
                y=100
                x=620

        if error_text != "":
            error_text_render = error_font.render(error_text, True, (235, 87, 87))
            error_text_render_rect = error_text_render.get_rect(right=save_button.right,  bottom=save_button.top - 10)
            screen.blit(error_text_render,  error_text_render_rect)

        x, y = pygame.mouse.get_pos()
        if save_button.collidepoint(x, y):
            pygame.draw.rect(screen, (65, 125, 155), save_button, border_radius=10)
            screen.blit(save_button_hover_text, save_button_text_rect)
        else:
            pygame.draw.rect(screen, (49, 95, 120), save_button, border_radius=10)
            screen.blit(save_button_text, save_button_text_rect)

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

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for key, field in all_field.items():
                    if field.collidepoint(event.pos):
                        active_field = key

                if save_button.collidepoint(event.pos):
                    try:
                        has_error = False
                        parsed_params=params.copy()
                        for key, value in edit_values.items():
                            if key == "steps":
                                parsed_params[key] = int(value)
                            else:
                                parsed_params[key] = float(value)

                        for i in parsed_params:
                            if i in greater_than_zero:
                                if  parsed_params[i] <= 0:
                                    error_text=(f"Значение в поле {i} должно быть больше 0")
                                    has_error=True
                                    break
                        if has_error == False:
                            params.update(parsed_params)
                            error_text = ""

                            return
                    except ValueError:
                        error_text = (f"Введите корректное число. Ошибка в поле {key}")

                if back_button.collidepoint(event.pos):
                    return

            if event.type == pygame.KEYDOWN:
                error_text = ""
                if active_field != None:
                    if event.key == pygame.K_BACKSPACE:
                        current_text = edit_values.get(active_field)
                        edit_values[active_field] = current_text[:-1]
                    elif event.unicode:
                        edit_values[active_field]+=event.unicode
                if event.key == pygame.K_ESCAPE:
                    return

            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
        clock.tick(60)