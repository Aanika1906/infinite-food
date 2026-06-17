import pygame
from pygame.locals import *
import random
pygame.init()
swidth=600
sheight=600
screen=pygame.display.set_mode((swidth,sheight))
score=0
gameover=False
pygame.display.set_caption("HUNGRY FISH GAME ")

class Block(pygame.sprite.Sprite):
    def __init__(self,color,width,height):
        super().__init__()
        self.image=pygame.Surface([width,height])#it will 
        self.image.fill(color)#it will fill color with the block
        self.rect=self.image.get_rect()
    def resetposition(self):
        self.rect.y=random.randrange(0,sheight)
        self.rect.x=random.randrange(0,swidth)
    def update(self):
        self.rect.y+=1
        if self.rect.y>580:
            self.resetposition()#regenrates it to the top with random x and y co ordinates

foodgroup=pygame.sprite.Group()
allspritesgroup=pygame.sprite.Group()

for i in range(200):
    food=Block("pink",20,15)
    food.rect.x=random.randrange(swidth)
    food.rect.y=random.randrange(sheight)
    foodgroup.add(food)
    allspritesgroup.add(food)

fish=Block("orange",40,30)
fish.rect.x=200
fish.rect.y=200
allspritesgroup.add(fish)

while True:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            exit()
    screen.fill("blue")
    allspritesgroup.update()
    pos=pygame.mouse.get_pos()#as you move mouse pos changing so have to change the fish pos to
    fish.rect.x=pos[0]#x co ordinate
    fish.rect.y=pos[1]#y co ordinate
    blockhitlist=pygame.sprite.spritecollide(fish,foodgroup,True)
    allspritesgroup.draw(screen)
    for i in blockhitlist:
        score+=1
        i.resetposition()
    font=pygame.font.SysFont("Serif",40)#decide the font and sizet on 
    reds=font.render("score: "+str(score),True,"green")#writes ithe screen 
    screen.blit(reds,(60,50))
    pygame.display.update()
