import pygame 
#intanalize pygame and screen dimensions
pygame.init()
SWIDTH, SLENGTH = 500, 500

# intanalize display surfaces ant set titles 
display_surface = pygame.display.set_mode((SWIDTH, SLENGTH))
pygame.display.set_caption('adding images and background image')

#load and scale image directly
background_image = pygame.transform.scale(pygame.image.load('jungle image.jpg').convert(),(SWIDTH, SLENGTH))

k_image = pygame.transform.scale(pygame.image.load('tiger.jpg').convert_alpha(),(200,200))
k_react = k_image.get_rect(center=(SWIDTH // 2, SLENGTH // 2 - 30))

#INTANALIZE FONT, RENDER TEXT, AND SET TEXT POSITION
text = pygame.font.Font(None, 36).render('Hello Jungle ', True, pygame.Color('black'))
text_rect = text.get_rect(center=(SWIDTH // 2, SLENGTH // 2 - 110))

def game_loop():
    clock = pygame.time.Clock()
    running = True 
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False 
        display_surface.blit(background_image, (0,0))
        display_surface.blit(k_image, k_react)
        display_surface.blit(text, text_rect)

        pygame.display.flip()

        clock.tick(30)

        pygame.quit()

if __name__ == '__main__':
    game_loop()