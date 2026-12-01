import pygame

# Settings
WINDOW_TITLE = "My Game"
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
BACKGROUND_COLOUR = (15, 15, 35)
FPS = 60

SHIP_SIZE = (60, 20)
SHIP_COLOUR = (80, 220, 120)
SHIP_SPEED = 6
BULLET_SPEED = 8
MAX_BULLETS = 3

ALIEN_ROWS = 3
ALIEN_COLUMNS = 8
ALIEN_SPACING = 80

class Ship(pygame.sprite.Sprite):
    def __init__(self) -> None:
        super().__init__()

        self.image = pygame.Surface(SHIP_SIZE)
        self.image.fill(SHIP_COLOUR)
        self.rect = self.image.get_rect()
        self.rect.midbottom = (SCREEN_WIDTH // 2, SCREEN_HEIGHT - 20)

    def update(self) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.rect.x -= SHIP_SPEED
        if keys[pygame.K_RIGHT]:
            self.rect.x += SHIP_SPEED

        if self.rect.left < 0:
            self.rect.left = 0

        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
            
def main() -> None:
    # initialize pygame
    pygame.init()

    # create a window
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(WINDOW_TITLE)

    clock = pygame.time.Clock()

    # run our game loop
    running = True

    ship = Ship()

    while running:
        # 1. Handle events (loop)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

        # 2. Update game state
        ship.update()

        # 3. Draw everything to the screen
        screen.fill(BACKGROUND_COLOUR)
        screen.blit(ship.image, ship.rect)

        pygame.display.flip()

        delta_time = clock.tick(FPS)
        print(delta_time)

    pygame.quit()


if __name__ == "__main__":
    main()