import os
import pygame
import random
import math

os.environ.setdefault("XDG_RUNTIME_DIR", f"/run/user/{os.getuid()}")
os.environ.setdefault("WAYLAND_DISPLAY", "wayland-0")
os.environ.setdefault("SDL_VIDEODRIVER", "wayland")

pygame.init()

WIDTH = 800
HEIGHT = 480

screen = pygame.display.set_mode(
    (WIDTH, HEIGHT), pygame.FULLSCREEN
)

pygame.display.set_caption("Rocky")
pygame.mouse.set_visible(False)

clock = pygame.time.Clock()

BACKGROUND = (8, 13, 22)
EYE_COLOR = (82, 222, 245)

next_blink = pygame.time.get_ticks() + 3000
blink_start = -1000

running = True

while running:
    now = pygame.time.get_ticks()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    screen.fill(BACKGROUND)

    # Natural blinking
    if now >= next_blink:
        blink_start = now
        next_blink = now + random.randint(2500, 6000)

    elapsed = now - blink_start
    blink = 1.0

    if 0 <= elapsed < 220:
        blink = max(
            0.06,
            1 - math.sin(math.pi * elapsed / 220)
        )

    # Gentle idle movement
    offset_x = int(math.sin(now / 1800) * 10)
    offset_y = int(math.sin(now / 1300) * 5)

    eye_width = 130
    eye_height = int(180 * blink)

    # Draw both eyes
    for center_x in (250, 550):
        eye = pygame.Rect(
            center_x - eye_width // 2 + offset_x,
            210 - eye_height // 2 + offset_y,
            eye_width,
            eye_height
        )

        pygame.draw.rect(
            screen,
            EYE_COLOR,
            eye,
            border_radius=min(45, eye_height // 2)
        )

    # Draw a friendly smile
    pygame.draw.arc(
        screen,
        EYE_COLOR,
        (350, 295, 100, 65),
        math.pi,
        2 * math.pi,
        6
    )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()