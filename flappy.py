import pygame,random,time,pyautogui
pygame.init()
WIDTH,HEIGHT = pyautogui.size()

font = pygame.font.SysFont('Arial',40)

bg = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption('FLAPPY BIRD')

flappycity = pygame.image.load('pygame/bgflappy.png')
flappycity = pygame.transform.scale(flappycity,(WIDTH* 1.5,HEIGHT))

ground = pygame.image.load('pygame/ground.png')
ground = pygame.transform.scale(ground,(WIDTH * 1.5,HEIGHT/4))

groundscrool = 0
scrollspeed = 5

cityx = 0

pass_pipe = False

score = 0

pipe_gap = 250
pipe_freaquency = 1500
last_pipe = pygame.time.get_ticks()- pipe_freaquency
print(pygame.time.get_ticks())

game_over = False
flying = False
class Pipes(pygame.sprite.Sprite):
    def __init__(self,x,y,pos):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load('pygame\pipe.png')
        self.rect = self.image.get_rect()
        if pos == 'top':
            self.image = pygame.transform.flip(self.image,False,True)
            self.rect.bottomleft = [x,y- pipe_gap//2 ]
        else:
            self.rect.topleft = [x,y + pipe_gap//2]
    def update(self):
        self.rect.x -= scrollspeed
        if self.rect.right < 0:
            self.kill()


class Flappy(pygame.sprite.Sprite):
    def __init__(self,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.images = []
        self.index = 0
        self.counter = 0
        self.velocity = 0
        for i in range(1,4):
            img = pygame.image.load(f'pygame/bird{i}.png')
            self.images.append(img)
        self.image = self.images[self.index]
        self.rect = self.image.get_rect()
        self.rect.center = [x,y]
        
    
    def update(self):
        if   flying:
            self.velocity += 0.5
            if self.velocity > 8:
                self.velocity = 8
            #print(self.velocity, self.rect.y)
            if self.rect.bottom < HEIGHT - HEIGHT/4 :
                self.rect.y += self.velocity

        if not game_over:
            if pygame.mouse.get_pressed()[0] == 1 :
                self.velocity = -10
            cooldown = 10
            self.counter += 1
            
            if self.counter > cooldown:
                self.counter = 0
                self.index += 1
                if self.index > 2:
                    self.index = 0 

            self.image = self.images[self.index]
            self.image = pygame.transform.rotate(self.image,self.velocity * 2)
        else:
            self.image = pygame.transform.rotate(self.image,-90)

pipe_group = pygame.sprite.Group()        

bird_group = pygame.sprite.Group()
bird = Flappy(100,HEIGHT/2)
bird_group.add(bird)


run = True
while run:
    # print(flying)
    #print(pygame.time.get_ticks())
    scoretext = font.render(f'score {score}', True,'Black')

    for e in pygame.event.get():
        if e.type == pygame.QUIT:  
            running = False
        if e.type == pygame.MOUSEBUTTONDOWN and not flying and not game_over:
            flying = True

    bg.blit(flappycity,(cityx,0))
    bg.blit(ground,(groundscrool,HEIGHT - HEIGHT/4))
    bird_group.draw(bg)
    
    pipe_group.draw(bg)
    
    if pygame.sprite.groupcollide(bird_group,pipe_group,False,False )or bird.rect.top < 0:
        game_over = True

    if len(pipe_group):
        if bird_group.sprites()[0].rect.left > pipe_group.sprites()[0].rect.left and bird_group.sprites()[0].rect.right < pipe_group.sprites()[0].rect.right and not pass_pipe:
            pass_pipe = True

        if bird_group.sprites()[0].rect.left > pipe_group.sprites()[0].rect.right and pass_pipe:
            score += 10
            pass_pipe = False

            print(score)

    if not game_over and flying:
        groundscrool -= scrollspeed
        bird_group.update()
        if groundscrool < -100:
            groundscrool = 0
        cityx -= scrollspeed
        if cityx < -100:
            cityx = 0
        timenow = pygame.time.get_ticks()
        #print(timenow)
        if timenow - last_pipe > pipe_freaquency:
            pipe_height = (random.randint(-100,100))
            bottom_pipe = Pipes(WIDTH,HEIGHT/2+pipe_height,'bottom')
            top_pipe = Pipes(WIDTH,HEIGHT/2 + pipe_height,'top')
            last_pipe = timenow
            pipe_group.add(top_pipe)
            pipe_group.add(bottom_pipe)

        pipe_group.update()
    bg.blit(scoretext,(50,50))
    pygame.display.update()
