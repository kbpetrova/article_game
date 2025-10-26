import pygame
import random
import time
from pygame.event import Event
image1 = pygame.image.load("плохо.webp")
image2 = pygame.image.load("средний.webp")
image3 = pygame.image.load("победа.webp")
pygame.init()

width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Article Game")

white = (255, 255, 255)
black = (0, 0, 0)
green = (0, 255, 0)
red = (255, 0, 0)

font = pygame.font.Font(None, 36)

articles = ["a", "an", "the"]
sentences = [
    {"sentence": "This is ____ apple.", "answer": "an"},
    {"sentence": "He saw ____ bird.", "answer": "a"},
    {"sentence": "She read ____ book.", "answer": "a"},
    {"sentence": "I like ____ tea.", "answer": "the"},
    {"sentence": "That's ____ cat.", "answer": "a"},
    {"sentence": "It's ____ amazing day!", "answer": "an"},
    {"sentence": "Open ____ window, please.", "answer": "the"},
    {"sentence": "He bought ____ car.", "answer": "a"},
    {"sentence": "Anna has a dog. ____ dog is very friendly.", "answer": "the"},
    {"sentence": "This is ____ very beautiful painting.", "answer": "a"},
    {"sentence": "Can you turn on ____ light, please?", "answer": "the"},
    {"sentence": "Is there ____ hotel near your house?", "answer": "a"},

]

score = 0
current_sentence_index = 0
background_color = white
game_over = False

def draw_articles():
    article_width = 100
    article_height = 50
    x_offset = 50
    y_offset = 50
    for i, article in enumerate(articles):
        rect = pygame.Rect(x_offset, y_offset + i * (article_height + 10), article_width, article_height)
        pygame.draw.rect(screen, white, rect)
        pygame.draw.rect(screen, black, rect, 2)
        text = font.render(article, True, black)
        text_rect = text.get_rect(center=rect.center)
        screen.blit(text, text_rect)

def show_splash_screen():
    screen.fill(white)
    title_font = pygame.font.Font(None, 80)
    title_text = title_font.render("Hello, player", True, black)
    title_rect = title_text.get_rect(center=(width // 2, height // 2 - 50))
    screen.blit(title_text, title_rect)

    button_color = (100, 100, 134)
    button_x = width // 2 - 220
    button_y = height // 2 + 70
    button_width = 400
    button_height = 100
    button_rect = pygame.Rect(button_x, button_y, button_width, button_height)
    pygame.draw.circle(screen, button_color, button_rect.center, button_height // 2)
    button_text = font.render("Start", True, white)
    button_text_rect = button_text.get_rect(center=button_rect.center)
    screen.blit(button_text, button_text_rect)

    pygame.display.flip()

    waiting_for_start = True
    while waiting_for_start:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                if button_rect.collidepoint(x, y):
                    waiting_for_start = False


show_splash_screen()


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and not game_over: #Условие elif
            x, y = pygame.mouse.get_pos()
            article_width = 100
            article_height = 50
            x_offset = 50
            y_offset = 50
            for i, article in enumerate(articles):
                rect = pygame.Rect(x_offset, y_offset + i * (article_height + 10), article_width, article_height)
                if rect.collidepoint(x, y):
                    if article == sentences[current_sentence_index]["answer"]:
                        score += 1
                        background_color = green
                    else:
                        background_color = red

                    screen.fill(background_color)
                    pygame.display.flip()
                    time.sleep(0.5)
                    background_color = white
                    current_sentence_index += 1
                    if current_sentence_index >= len(sentences):
                        game_over = True
                    break

    screen.fill(background_color)

    score_text = font.render(f"Score: {score}", True, black)
    screen.blit(score_text, (10, 10))

    if not game_over:
        draw_articles()

        sentence_text = font.render(sentences[current_sentence_index]["sentence"], True, black)
        sentence_rect = sentence_text.get_rect(center=(width // 2, height // 2))
        screen.blit(sentence_text, sentence_rect)
    else:
        final_score_text = font.render(f"Final Score: {score} out of 12", True, black)
        final_score_rect = final_score_text.get_rect(center=(width // 4, height // 2))
        screen.blit(final_score_text, final_score_rect)
        def display_result_image(screen, score):
            """Отображает картинку в зависимости от счета."""

            if 1 <= score <= 4:
                screen.blit(image1, (350,150))  
            elif 5 <= score <= 8:
                screen.blit(image2, (400, 130))
            elif 9 <= score <= 12:
                screen.blit(image3, (400, 150))

        display_result_image(screen, score)
    pygame.display.flip()

pygame.quit()