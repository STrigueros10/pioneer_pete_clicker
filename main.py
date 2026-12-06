# Pioneer Clicker + NEW FEATURE: Helpers (auto-clicker)
# Helpers earn points every second without clicking.

import os
import pygame

# === SETUP ===
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()
screen = pygame.display.set_mode((600, 700))
pygame.display.set_caption("Pioneer Clicker")
font = pygame.font.Font(None, 48)
small_font = pygame.font.Font(None, 28)            # NEW: smaller text for the button
clock = pygame.time.Clock()

click_img = pygame.image.load("pete.png")
logo_img = pygame.image.load("Store.png")
click_img = pygame.transform.scale(click_img, (300, 261))

click_rect = click_img.get_rect(topleft=(150, 30))
logo_rect = logo_img.get_rect(topleft=(180, 540))
helper_rect = pygame.Rect(20, 360, 160, 80)        # NEW: Helper button (x, y, width, height)

# === GAME VARIABLES ===
score = 0
ppc = 1
cost = 100
helpers = 0                                        # NEW: how many helpers you own
helper_cost = 50                                   # NEW: price of the next helper
last_tick = pygame.time.get_ticks()                # NEW: time of the last helper payout

# === MAIN GAME LOOP ===
running = True
while running:

    # --- Handle events ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if click_rect.collidepoint(event.pos):
                score = score + ppc

            if logo_rect.collidepoint(event.pos) and score >= cost:
                score = score - cost
                ppc = ppc + 1
                cost = int(cost * 1.5)

            # NEW: buy a helper (check, pay, apply, raise price)
            if helper_rect.collidepoint(event.pos) and score >= helper_cost:
                score = score - helper_cost
                helpers = helpers + 1
                helper_cost = int(helper_cost * 1.5)

    # NEW: every 1000 milliseconds (1 second), each helper adds 1 point
    now = pygame.time.get_ticks()
    if now - last_tick >= 1000:
        score = score + helpers
        last_tick = now

    # --- Draw everything ---
    screen.fill((246, 139, 31))                    # CHANGED: Pioneer orange background
    screen.blit(click_img, click_rect)

    screen.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (200, 360))
    screen.blit(font.render(f"PPC: {ppc}", True, (0, 0, 0)), (200, 410))
    screen.blit(font.render(f"Upgrade: {cost}", True, (0, 0, 0)), (200, 460))
    screen.blit(small_font.render(f"Per second: {helpers}", True, (0, 0, 0)), (200, 505))  # NEW

    if score >= cost:
        screen.blit(logo_img, logo_rect)

    # NEW: green button if you can afford a helper, gray if you can't
    if score >= helper_cost:
        button_color = (0, 150, 0)
    else:
        button_color = (160, 160, 160)
    pygame.draw.rect(screen, button_color, helper_rect)
    screen.blit(small_font.render("Buy Helper", True, (255, 255, 255)), (35, 375))
    screen.blit(small_font.render(f"Cost: {helper_cost}", True, (255, 255, 255)), (35, 405))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()