import pygame
pygame.init()
screen = pygame.display.set_mode((800,600))
pygame.display.set_caption("Тамагочи: Мини Гриша")

bg_image = pygame.image.load("images/room_background.jpeg")
bg_image = pygame.transform.scale(bg_image, (800, 600))

grisha_image = pygame.image.load("images/нейтральный.png")
grisha_image = pygame.transform.scale(grisha_image, (250, 350))
running = True
while running:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			running = False
	screen.blit(bg_image, (0, 0))
	screen.blit(grisha_image, (275, 200))
	pygame.display.flip()
pygame.quit()