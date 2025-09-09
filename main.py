import sys
import pygame
import random
from images import get_frames
import math
pygame.init()
pygame.mixer.init()
pygame.font.init()
FPS=60
WIDTH=800
HEIGHT=800
sound_manager={
    "plasma_shoot":pygame.mixer.Sound("sounds/plasma.mp3"),
}

run = True
defeat = False
victory = False
pause=False

screen=pygame.display.set_mode((WIDTH, HEIGHT))
clock=pygame.time.Clock()
pygame.mixer.music.load(r"sounds\background.mp3")
pygame.mixer.music.play()
pygame.mixer.music.set_volume(0.1)
sys_font=pygame.font.SysFont("Garamond",72,italic=True)
text=sys_font.render("РИЧ",True,"#ff0000")

bullets = pygame.sprite.Group()
all_sprites = pygame.sprite.Group()
meteors=pygame.sprite.Group()

bullet_img = get_frames("img/Missile/Sulphuric_Blast.webp")
Meteors_img=get_frames("img/Meteor/Holy_Meteor.webp")
explosion_img = get_frames(r"img\Effects\Eclipse_Blast.webp")
class __Sprite__(pygame.sprite.Sprite):
    def __init__(self,
        *groups:pygame.sprite.Group,
        image:list[pygame.Surface],
        coordinate=(WIDTH/2,HEIGHT/2,),
        scale: float =1,
        degree:int=0,
        speed_animation:float =0,
        null_frame:bool=False,
        loops:int=0,
        
    ):
        super().__init__(*groups)
        self.frames=image.copy()
        if null_frame:
            self.frames.insert(0,pygame.Surface((0,0)))
            
        self.scale=scale
        self.degree=degree
        self.update_settings()
        
        self.image=self.frames[0]
        self.rect=self.image.get_rect(center=coordinate)
        
        self.loops = loops
        self.repeat_count = 0
        
        self.time_animation=0
        self.animation_speed=speed_animation
        self.delay_frame=1
        self.current_frame_i=0
        
        self.mask=pygame.mask.from_surface(self.frames[0])
        
        self.can= True
        
    def update_settings(self):
        for i in range(len(self.frames)):
            self.frames[i]=pygame.transform.rotate(self.frames[i],self.degree,)
            self.frames[i]=pygame.transform.scale(self.frames[i],(self.frames[i].get_width()*self.scale,self.frames[i].get_height()*self.scale,))
    def update(self):
        self.update_frame()
        
    def update_frame(self):
        self.time_animation+=self.animation_speed
        if self.time_animation>self.delay_frame:
            self.time_animation=0
            self.current_frame_i+=1
            if self.current_frame_i>len(self.frames)-1:
                self.current_frame_i=0
                self.repeat_count+=1
            self.image=self.frames[self.current_frame_i]

    def draw_hp_bar(self):
        bar_width = 100
        bar_height = 10
        fill = (self.current_health / self.max_health) * bar_width
        pygame.draw.rect(screen, "#ff0000", (self.rect.centerx - bar_width // 2, self.rect.bottom + 5, bar_width, bar_height))
        pygame.draw.rect(screen, "#33ff00", (self.rect.centerx - bar_width // 2, self.rect.bottom + 5, fill, bar_height))


class Missile(__Sprite__):
    def __init__(self, *groups, x, y,damage=50, speed=8):
        super().__init__(*groups, image=bullet_img, coordinate=(x,y), scale=1, speed_animation=0.8, degree=0)
        self.speed=speed
        self.damage = damage
        sound_manager["plasma_shoot"].play()
    def update(self):
        super().update()
        radians=math.radians(self.degree+90)
        dx=math.cos(radians)*self.speed
        dy=-math.sin(radians)*self.speed
        self.rect.x+=dx
        self.rect.y+=dy
        if (0<self.rect.y>HEIGHT) and (0<self.rect.x>WIDTH):
            self.kill()
            
class Ship(__Sprite__):
    def __init__(self,*groups, image, scale=1, degree=0):
        super().__init__(*groups, image=image, scale=scale, degree=degree)  
        self.rect = self.image.get_rect(center=(WIDTH//2, HEIGHT-100))
        self.time_shoot = 0
        self.speed_shoot = 0.07
        self.delay_shoot = 1
        self.can_shoot = True
    def update(self):
        super().update()
        
        
    
        if not self.can_shoot:
            self.time_shoot += self.speed_shoot
            if self.time_shoot > self.delay_shoot:
                self.can_shoot = True
                self.time_shoot = 0
        
        key_press=pygame.key.get_pressed()
        # mouse_press=pygame.mouse.get_pressed()
        self.rect.center=pygame.mouse.get_pos()
        if key_press[pygame.K_SPACE] and self.can_shoot: #Нажата левая кнопка
            Missile(all_sprites, bullets, x=self.rect.centerx, y=self.rect.top)
            self.can_shoot = False
            
                
class Meteor(__Sprite__):
    def __init__(self, x, y, health=100,):
        super().__init__(all_sprites, meteors,  image=Meteors_img,coordinate=(x,y), scale=1,degree=180,speed_animation=0.8)
        self.speed_y = 2 
        self.health = health

    def update(self):
        super().update()
        self.rect.y += self.speed_y  
        if self.rect.y >HEIGHT:  # Удаляем, если вышло за экран
            self.kill()
#        if pygame.sprite.spritecollide ( self,bullets, False,pygame.sprite.collide_mask):
#            self.kill
        
        for bullet in pygame.sprite.spritecollide(self, bullets, True, pygame.sprite.collide_mask):
            self.health -= bullet.damage
            if self.health < 0:
                self.kill()
                Explosion(all_sprites, coordinate=self.rect.center, degree=bullet.degree)  
            bullet.kill()               
class __Effect__(__Sprite__):
        def __init__(self, *groups, image, scale=1, degree=0, coordinate=(WIDTH/2, HEIGHT/2), speed_animation=0, loops=0, delay=0, null_frame=False):
            super().__init__(*groups, image=image, scale=scale, degree=degree, coordinate=coordinate, speed_animation=speed_animation, loops=loops, null_frame=null_frame)
            self.delay = delay   #задержка
            self.time = 0
        def update(self):
            if self.time < self.delay:
                self.time += 1
            if self.time >= self.delay:
                super().update()
            if self.repeat_count > self.loops:
                self.kill()
                 
class Explosion(__Effect__):
    def __init__(self, *groups, coordinate=(WIDTH/2, HEIGHT/2), degree=0):
        super().__init__(*groups, coordinate=coordinate, image=explosion_img, scale=1,degree=degree, speed_animation=0.4, loops=0)
    def update(self):
        super().update()

player = Ship(all_sprites, image=[pygame.image.load("img/Ship/Grasshopper.png")], degree=0)


for i in range(5):
    Meteor(random.randint(0,800),random.randint(-800,-600))
while run:
    clock.tick(FPS)
    if pygame.sprite.spritecollide(player, meteors, False,pygame.sprite.collide_mask):
            player.kill()
            print("Game Over")
            sys.exit()
    if len(meteors.sprites()) < 10:
        Meteor(random.randint(0,800),random.randint(-600,0),)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        
    screen.fill((0,0,0))
    all_sprites.draw(screen)
    screen.blit(text,(WIDTH/2-text.get_width()/2,HEIGHT/2-text.get_height()/2))
    pygame.display.update()
    all_sprites.update()