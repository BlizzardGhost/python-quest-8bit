# main.py — Minijuego 8-bit para navegador
import pygame as pg

SCALE = 3
WIDTH, HEIGHT = 320, 180
FPS = 60
SPEED = 2

def main():
    pg.init()
    screen = pg.display.set_mode((WIDTH * SCALE, HEIGHT * SCALE))
    surf = pg.Surface((WIDTH, HEIGHT))
    clock = pg.time.Clock()

    player = pg.Rect(150, 90, 8, 8)
    coins = [pg.Rect(40, 40, 8, 8), pg.Rect(260, 120, 8, 8)]
    score = 0
    font = pg.font.SysFont("Courier", 12)
    running = True

    while running:
        for e in pg.event.get():
            if e.type == pg.QUIT:
                running = False

        keys = pg.key.get_pressed()
        dx = (keys[pg.K_RIGHT] - keys[pg.K_LEFT]) * SPEED
        dy = (keys[pg.K_DOWN] - keys[pg.K_UP]) * SPEED
        player.x = max(0, min(WIDTH - player.w, player.x + dx))
        player.y = max(0, min(HEIGHT - player.h, player.y + dy))

        for c in coins[:]:
            if player.colliderect(c):
                coins.remove(c)
                score += 1

        surf.fill((12, 12, 20))
        for x in range(0, WIDTH, 16):
            pg.draw.line(surf, (20, 20, 32), (x, 0), (x, HEIGHT))
        for y in range(0, HEIGHT, 16):
            pg.draw.line(surf, (20, 20, 32), (0, y), (WIDTH, y))

        pg.draw.rect(surf, (80, 255, 120), player)
        for c in coins:
            pg.draw.rect(surf, (255, 240, 120), c)

        hud = font.render(f"Score: {score}", True, (200, 220, 255))
        surf.blit(hud, (4, 4))
        pg.transform.scale(surf, (WIDTH * SCALE, HEIGHT * SCALE), screen)
        pg.display.flip()
        clock.tick(FPS)

    pg.quit()

if __name__ == "__main__":
    main()
