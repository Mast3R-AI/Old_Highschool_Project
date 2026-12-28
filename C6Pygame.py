import pygame

SCREEN_WIDTH = 1600
SCREEN_HEIGHT = 900

class PygameWindow:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        audio = pygame.mixer_music.load("content/output.mp3")

        background = pygame.surface.Surface([SCREEN_WIDTH, SCREEN_HEIGHT])
        background.fill((160, 160, 160))
        rect_record_position = pygame.Rect(200, 840, 1200, 50)
        pygame.draw.rect(background, (0, 0, 0), rect_record_position, 5, border_radius= 15)

        screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
        clock = pygame.time.Clock()


        font = pygame.font.Font(None, 32)
        t = open('content/original.txt', 'r', encoding='utf-8')

        ### Rozdzielanie tekstu na podwojne linie tekstu
        double_line = []
        for number, line in enumerate(t):
            if number % 2 == 0:
                temp_line = line
            else:
                double_line.append([temp_line, line])
                temp_line = ""
        if temp_line != "":
            double_line.append([temp_line])
        t.close()


        def TextDisplay(verse_number = 0):
            y = 0
            screen.blit(background, (0, 0))
            for y1, text in enumerate(double_line):
                if y1 >= verse_number:
                    y += 30
                    for line in text:
                        y += 25
                        rendered_text = font.render(line, True, (0, 0, 0))
                        screen.blit(rendered_text, (50, y))
                elif y1 + 1 == verse_number:
                    y += 30
                    for line in text:
                        y += 25
                        rendered_text = font.render(line, True, (80, 0, 50))
                        screen.blit(rendered_text, (50, y))
        TextDisplay()

        def change_audio_position():
            current_position = pygame.mixer_music.get_pos()
            if current_position != -1:
                # pygame.mixer_music.set_pos(current_position + position_variable * 1000)
                print(f"position variable: {position_variable} sekund")
                pygame.mixer_music.set_pos(current_position / 1000 + position_variable)

        pygame.mixer_music.play()
        position_variable = 0
        tag_list = []
        status = True
        while status:
            for event in pygame.event.get():    
                if event.type == pygame.QUIT:
                    status = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        tag_list.append(round(pygame.mixer_music.get_pos() / 1000 + position_variable, 2))
                        print(tag_list)
                        TextDisplay(len(tag_list))
                    elif event.key == pygame.K_BACKSPACE:
                        if len(tag_list) != 0:
                            tag_list.pop(-1)
                            TextDisplay(len(tag_list))

                    elif event.key == pygame.K_b:
                        if pygame.mixer.music.get_busy():
                            pygame.mixer_music.pause()
                    elif event.key == pygame.K_n:
                        if not pygame.mixer.music.get_busy():
                            pygame.mixer_music.unpause()
                        
                    elif event.key == pygame.K_a:
                        pygame.mixer_music.stop()
                        position_variable = 0
                        pygame.mixer_music.play()

                    elif event.key == pygame.K_LEFT:
                        position_variable -= 5
                        change_audio_position()
                        print("audio position", pygame.mixer_music.get_pos() / 1000 + position_variable)
                    elif event.key == pygame.K_RIGHT:
                        position_variable += 5
                        change_audio_position()
                        print("audio position", pygame.mixer_music.get_pos() / 1000 + position_variable)
                    elif event.key == pygame.K_UP:
                        current_volume = pygame.mixer_music.get_volume()
                        if current_volume + 0.1 < 1.0:
                            pygame.mixer_music.set_volume(current_volume + 0.1)
                        else:
                            pygame.mixer_music.set_volume(1)
                        print(current_volume)
                    elif event.key == pygame.K_DOWN:
                        current_volume = pygame.mixer_music.get_volume()
                        if 0 < current_volume - 0.1:
                            pygame.mixer_music.set_volume(current_volume - 0.1)
                        else:
                            pygame.mixer_music.set_volume(0.0)
                        print(current_volume)
            
            pygame.display.update()

        clock.tick(10)
        pygame.quit()
        self.tag_list = tag_list

    def TagList(self):
        return self.tag_list

#testy
# window = PygameWindow()
# tag_list = window.TagList()
# print(f"final tag list: {tag_list}")