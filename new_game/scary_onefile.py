import pygame
import sys
import time
import os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# Цвета фона (RGB)
COLORS_BG = [
    (255, 0, 0),   # красный
    (0, 0, 0),     # чёрный
    (139, 0, 0),   # тёмно-красный
    (64, 0, 0)     # очень тёмный красный
]

THREAT_TEXT = [
    "ВНИМАНИЕ!",
    "",
    "Ваши данные зашифрованы и готовы к публикации.",
    "Вы должны перевести 500 BTC на указанный кошелёк",
    "в течение 3 часов, иначе все ваши личные файлы",
    "попадут в открытый доступ в даркнете.",
    "",
    "Кошелёк: 1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
    "",
    "Не пытайтесь выключить компьютер — таймер не сбросить."
]

# ПУТИ К ФАЙЛАМ (относительно папки assets)
IMAGE_PATH = resource_path(os.path.join("assets", "scary.jpg"))
SOUND_PATH = resource_path(os.path.join("assets", "sound.mp3"))

def scary_program():
    pygame.init()
    pygame.mixer.init()

    try:
        pygame.mixer.music.load(SOUND_PATH)
        pygame.mixer.music.play(-1)
    except Exception as e:
        print(f"Sound error: {e}")

    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    pygame.display.set_caption("")
    width, height = screen.get_size()

    try:
        img_original = pygame.image.load(IMAGE_PATH).convert_alpha()
        target_width = int(width * 0.6)
        scale = target_width / img_original.get_width()
        target_height = int(img_original.get_height() * scale)
        img_scaled = pygame.transform.scale(img_original, (target_width, target_height))
        img_rect = img_scaled.get_rect(center=(width // 2, height // 2 - 50))
    except Exception as e:
        print(f"Image error: {e}")
        img_scaled = None
        img_rect = None

    font_big = pygame.font.SysFont("arial", 36)
    font_small = pygame.font.SysFont("arial", 28)

    bg_index = 0
    last_blink = time.time()
    blink_interval = 0.3
    clock = pygame.time.Clock()
    running = True

    while running:
        if time.time() - last_blink >= blink_interval:
            bg_index = (bg_index + 1) % len(COLORS_BG)
            last_blink = time.time()

        screen.fill(COLORS_BG[bg_index])

        if img_scaled and img_rect:
            screen.blit(img_scaled, img_rect)

        y_offset = height - 280
        for i, line in enumerate(THREAT_TEXT):
            if i == 0:
                surf = font_big.render(line, True, (255, 255, 0))
            else:
                surf = font_small.render(line, True, (255, 255, 255))
            rect = surf.get_rect(center=(width // 2, y_offset + i * 35))
            screen.blit(surf, rect)

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                running = False

        clock.tick(60)

    pygame.mixer.music.stop()
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    time.sleep(2)
    scary_program()