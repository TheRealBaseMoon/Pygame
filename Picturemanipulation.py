import pygame 

pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 500, 500

display_surface = pygame.display.set_module((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('Adding image and background image')

background_image = pygame.transform.scale(
    pygame.image.load('background.png').convert(),
    (SCREEN_WIDTH, SCREEN_HEIGHT))

text = pygame.font.Font("Arial", 36).render('Hello World', 
                                            True,
                                            pygame.Color('black'))

def game_loop():
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        display_surface.blit(background_image,(0, 0))

        pygame.display.flip()

        clock.tick(30)
    pygame.quit()

if __name__ = '__main__':
    game_loop()