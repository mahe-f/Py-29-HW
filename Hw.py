import pygame
import random

# Initialize pygame
pygame.init()

# Colors (RGB format)
SURF_COLOR = (255, 192, 203)   # Pink
BLUE = (0, 0, 255)
WHITE = (255, 255, 255)

# Sprite Class
class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(SURF_COLOR)
        pygame.draw.rect(self.image, color, (0, 0, width, height))
        self.rect = self.image.get_rect()

    def moveRight(self, pixels):
        self.rect.x += pixels

    def moveLeft(self, pixels):
        self.rect.x -= pixels

    def moveForward(self, speed):
        self.rect.y -= speed   # Move UP

    def moveBack(self, speed):
        self.rect.y += speed   # Move DOWN


# Screen setup
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Add Sprite")

# Sprite group
all_sprites_list = pygame.sprite.Group()

# Create sprites
sp1 = Sprite(BLUE, 20, 30)
sp1.rect.x = random.randint(10, 580)
sp1.rect.y = random.randint(10, 580)
all_sprites_list.add(sp1)

sp2 = Sprite(WHITE, 20, 30)
sp2.rect.x = random.randint(10, 580)
sp2.rect.y = random.randint(10, 580)
all_sprites_list.add(sp2)

# Game loop
running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_x:
                running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        sp1.moveLeft(5)
    if keys[pygame.K_RIGHT]:
        sp1.moveRight(5)
    if keys[pygame.K_UP]:
        sp1.moveForward(5)
    if keys[pygame.K_DOWN]:
        sp1.moveBack(5)

    # Drawing
    screen.fill(SURF_COLOR)
    all_sprites_list.draw(screen)
    pygame.display.flip()

    clock.tick(60)

pygame.quit()
