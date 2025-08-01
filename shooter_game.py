#Создай собственный Шутер!

#создай игру "Лабиринт"!
from pygame import *
from random import *
from time import time as tm


clock = time.Clock()
FPS = 60
#создай окно игры
pulas = sprite.Group()
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, palyer_x, player_y, player_speed, w, h):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (w, h))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = palyer_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))



class PlayerSprite(GameSprite):
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys_pressed[K_RIGHT] and self.rect.x < 595:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet('pelmen.png',self.rect.centerx,self.rect.top,-15,25,25)
        pulas.add(bullet)


pokormil = 0
lost = 0
class Enemy(GameSprite):
    def update(self):
        global lost
        self.rect.y += self.speed
        if self.rect.y >= 500:
            lost += 1
            self.rect.y = -50
            self.rect.x = randint(0,600)

class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y <= -50:
            self.kill()

class Asteroid(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y >= 500:
            self.rect.y = -50
            self.rect.x = randint(0,600)
            

asteroids = sprite.Group()  
for ast in range(3):
    asteroid = Asteroid('asteroid.png',randint(0,600),-100,randint(1,2),50,50)     
    asteroids.add(asteroid)

monsters = sprite.Group()            
for mons in range(5):
    monster = Enemy('shlepa.png',randint(0,600),-100,randint(1,2),100,50)
    monsters.add(monster)



        



kastryla = PlayerSprite('kastryla.png', 570, 420, 5, 80, 60)
pelmen = Bullet('pelmen.png', 900,700,3,100,100)




window = display.set_mode((700, 500))
display.set_caption("Покорми шлёпу")
background = transform.scale(image.load("fon.jpg"), (700, 500))

game = True
finish = False

mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
fire = mixer.Sound('fire.ogg')
mixer.music.set_volume(0.3)

font.init()
font1 = font.SysFont("Arial", 70)
win = font1.render('YOU WIN!', True,(0,255,0))
lose = font1.render("YOU LOSE!", True,(255,0,0))
font2 = font.SysFont('Arial', 25)
font3 = font.SysFont('Arial',25)
reloading = font3.render('RELOADING',True,(255,0,0))
num_fire = 0
rel_time = False

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire < 5 and rel_time == False:
                    num_fire += 1
                    kastryla.fire()
                    fire.play()
                if num_fire >= 5 and rel_time == False:
                    rel_time = True
                    start = tm()



    if finish != True:
        window.blit(background, (0, 0))
        lost_text = font2.render('Пропущено:' + str(lost), 1, (255,255,255))
        pokormil_text = font2.render('Покормлено' + str(pokormil),1,(255,255,255)) 
        window.blit(lost_text, (0,25))
        window.blit(pokormil_text, (0,5))
        kastryla.update()
        kastryla.reset()
        pulas.update()
        pulas.draw(window)
        monsters.update()
        monsters.draw(window)
        asteroids.update()
        asteroids.draw(window)
        sprites_list = sprite.groupcollide(monsters, pulas,True,True)

        if rel_time == True:
            end = tm()
            if end - start < 3:
                window.blit(reloading,(350,400))
            else:
                num_fire = 0
                rel_time = False


        
        for monster in sprites_list:
            pokormil += 1 
            monster = Enemy('shlepa.png',randint(0,600),-50,randint(1,3),100,50)
            monsters.add(monster)
        if lost >= 5 or sprite.spritecollide(kastryla,monsters,False) or sprite.spritecollide(kastryla,asteroids,False):
            window.blit(lose,(250,200))
            finish = True
        if pokormil >= 10:
            window.blit(win,(250,200))
            finish = True


    display.update()
    clock.tick(FPS)
