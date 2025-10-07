import pygame, pyautogui, random
pygame.init()

WIDTH,HEIGHT = pyautogui.size()
bg = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('TREXRUNNER')

trexwrld =pygame.image.load('pygame/background.png')  
trexwrld= pygame.transform.scale(trexwrld, (WIDTH * 1.5, HEIGHT))

ground =pygame.image.load('pygame/bground.png')
ground = pygame.transform.scale(ground, (WIDTH* 2, HEIGHT// 4))

groundscroll =0
scrollspeed =5
cityx= 0

class Cactus(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.x = WIDTH
        self.y = HEIGHT - HEIGHT // 4
        self.images  = []
        for c in range(1,5):
            img = pygame.image.load(f'pygame/cacti{c}.png')
            img = pygame.transform.scale(img, (100, 120))
            self.images.append(img)

        self.image = random.choice(self.images)
        self.rect = self.image.get_rect()
        self.rect.bottom = HEIGHT - HEIGHT // 4   
        self.rect.x = WIDTH + random.randint(100, 400)

    def update(self):
        self.rect.x -= scrollspeed
        if self.rect.right < 0:
            self.kill()




class Trex(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image= pygame.image.load('pygame/dinoo1.png')
        self.image =pygame.transform.scale(self.image, (160, 160))
        self.rect =self.image.get_rect()
        self.rect.center = (x, y)

        self.velocity_y = 0
        self.gravity = 1
        self.ground = y
        self.jumping =False

    def update(self):
        self.velocity_y += self.gravity  
        self.rect.y += self.velocity_y
     
        if self.rect.y>= self.ground:
            self.rect.y= self.ground
            self.velocity_y= 0
            self.jumping= False

    def jump(self):
        if not self.jumping:   
            self.velocity_y= -20
            self.jumping= True


dino = Trex(100, HEIGHT - HEIGHT // 4- 80)
dino_group = pygame.sprite.Group(dino)
cactus_group = pygame.sprite.Group()
# c = Cactus()
# Cactus.add(c)
# print(c)
#if SPACE IS PRESSED JUMP
run = True
spawn_timer = 0
while run:

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            run = False
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_SPACE:
                dino.jump()

    bg.blit(trexwrld, (cityx, 0))
    bg.blit(ground, (groundscroll, HEIGHT - HEIGHT // 4))

    spawn_timer += 1
    if spawn_timer > 100:  
        cactus_group.add(Cactus())
        spawn_timer = 0

    dino_group.update()
    cactus_group.update()
    dino_group.draw(bg)
    cactus_group.draw(bg)

    groundscroll -= scrollspeed
    if groundscroll < -WIDTH:
        groundscroll = 0
    cityx -= scrollspeed
    if cityx <-WIDTH // 2:
        cityx = 0

    if pygame.sprite.spritecollide(dino, cactus_group, False):
        print("Game Over!")
        run = False
    pygame.display.update()
