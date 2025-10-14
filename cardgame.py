import pygame
import random
import requests
import io

pygame.init()

WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Card Guessing Game")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

font = pygame.font.Font(None, 48)
small_font = pygame.font.Font(None, 36)

card_url = "https://i.pinimg.com/236x/a4/21/43/a4214361df73d1d2e613c38fb53c553f.jpg"
response = requests.get(card_url)
card_image = pygame.image.load(io.BytesIO(response.content))
card_image = pygame.transform.scale(card_image, (120, 180))

card_a_rect = pygame.Rect(200, 150, 120, 180)
card_b_rect = pygame.Rect(500, 150, 120, 180)

words = [
    "DOCTOR", "AUTHOR", "DENTIST", "UMBRELLA", "VINEGAR", "SCIENTIST", "POWDER",
    "BISCUIT", "POTATO", "FAN", "NIECE", "SISTER", "SPIDERMAN", "IRONMAN", 
    "BATMAN", "HULK", "AURORA", "MOANA", "CINDERELLA", "SNOW WHITE", 
    "BEAUTY", "BEAST", "CHRISTMAS", "LION", "SIMBA", "MUFASA", "NALA", 
    "HAKUNA MATATA", "RAPUNZEL"
]

selected_word = ""
jumbled_word = ""
guess = ""
message = ""
game_over = False

def jumble_word(word):
    word_list = list(word.replace(" ", ""))  
    random.shuffle(word_list)
    return ''.join(word_list)

def draw_text(text, font, color, surface, x, y):
    textobj = font.render(text, True, color)
    textrect = textobj.get_rect(center=(x, y))
    surface.blit(textobj, textrect)

def reset_game():
    global selected_word, jumbled_word, guess, message, game_over
    selected_word = ""
    jumbled_word = ""
    guess = ""
    message = ""
    game_over = False

running = True
while running:
    screen.fill(BLACK)

    if not selected_word:
        draw_text("Select a Card!", font, WHITE, screen, WIDTH // 2, 50)
        screen.blit(card_image, card_a_rect.topleft)
        screen.blit(card_image, card_b_rect.topleft)
        draw_text("Card A", small_font, WHITE, screen, card_a_rect.centerx, card_a_rect.bottom + 20)
        draw_text("Card B", small_font, WHITE, screen, card_b_rect.centerx, card_b_rect.bottom + 20)
    else:
        draw_text("Jumbled Word: " + jumbled_word, font, WHITE, screen, WIDTH // 2, HEIGHT // 2 - 50)
        draw_text("Your Guess: " + guess, small_font, WHITE, screen, WIDTH // 2, HEIGHT // 2)
        
        if message:
            draw_text(message, font, GREEN if "right" in message else RED, screen, WIDTH // 2, HEIGHT // 2 + 100)

        reset_button = pygame.Rect(WIDTH // 2 - 75, HEIGHT // 2 + 150, 150, 50)
        pygame.draw.rect(screen, GREEN, reset_button)
        draw_text("Reset Game", small_font, BLACK, screen, WIDTH // 2, HEIGHT // 2 + 175)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and selected_word and not game_over:
            if event.key == pygame.K_RETURN:
                if guess.upper() == selected_word:
                    message = "Yay! You got it right!"
                else:
                    message = "Oops! Try again."
                game_over = True
            elif event.key == pygame.K_BACKSPACE:
                guess = guess[:-1]
            else:
                guess += event.unicode.upper()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if not selected_word:  
                if card_a_rect.collidepoint(event.pos):
                    selected_word = random.choice(words)
                    jumbled_word = jumble_word(selected_word)
                elif card_b_rect.collidepoint(event.pos):
                    selected_word = random.choice(words)
                    jumbled_word = jumble_word(selected_word)
            elif game_over:  
                reset_game()

    pygame.display.flip()

pygame.quit()
