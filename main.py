import pygame
import random
import math
import time
import os

path = os.getcwd()


# initialisation de Pygame
pygame.init()

# paramètres de la fenêtre
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Jeu de tir")







# classes pour le joueur et les ennemis
class Player:
    def __init__(self, x, y, additional_cooldown,hp,additional_damage,speed,type_of_emotion):
        self.x = x
        self.y = y

        self.speed = speed

        self.additional_cooldown = additional_cooldown

        self.hp = hp
        self.max_hp = hp
        self.width_of_health_bar = self.hp/ self.max_hp * 150
        self.time_of_the_hit = pygame.time.get_ticks()

        self.moving_left = False
        self.moving_right = False
        self.moving_up = False
        self.moving_down = False

        self.last_shot = pygame.time.get_ticks()

        self.width = 20
        self.height = 20



        self.additional_damage = additional_damage

        self.coins = 0

        self.types_de_projectiles = [] # une liste de projectiles, initialisée avec un projectile par défaut
        self.active_projectile_index = 0 # l'index du projectile actif dans la liste des projectiles

        #font pour les noms
        self.font = pygame.font.Font(None, 12)
        self.list_of_name = ["Colere", "degout", "Calme", "Tristesse", "Joie", "Surprise"]
                            #red, orange,violet,blue,vert, jaune

        self.type_of_emotion = type_of_emotion
        
        if self.type_of_emotion == 0: # Anger
            self.additional_damage += 1
            self.max_hp = int(self.max_hp/3)
            self.hp = self.max_hp
            self.speed += 0.5
            self.name = self.list_of_name[self.type_of_emotion]
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), 'image\\anger.png'))
            
            self.text_color = (255,0,0)

        elif self.type_of_emotion == 1: # digust
            self.additional_damage += 1
            self.additional_cooldown -= 400
            self.name = self.list_of_name[self.type_of_emotion]
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), "image\\digust.png"))
            
            self.text_color = (124,124,0)
        elif self.type_of_emotion == 2: # calmness
            self.max_hp += 10
            self.hp = self.max_hp
            self.additional_cooldown -= 400
            self.name = self.list_of_name[self.type_of_emotion]
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), "image\\calmness.png"))
            
            self.text_color = (255,0,220)
        elif self.type_of_emotion == 3: # Sadness
            self.speed += 2
            self.max_hp = int(self.max_hp/1.5)
            self.hp = self.max_hp
            self.additional_cooldown -= 400
            self.name = self.list_of_name[self.type_of_emotion]
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), "image\\sadness.png"))
            
            self.text_color = (0,0,255)
        elif self.type_of_emotion == 4: # Happyness
            self.additional_cooldown -= 500
            self.name = self.list_of_name[self.type_of_emotion]
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), "image\\happyness.png"))
            
            self.text_color = (0,255,0)
        elif self.type_of_emotion == 5: # surprise
            self.additional_cooldown += 500
            self.additional_damage += 2
            self.speed += 1
            self.name = self.list_of_name[self.type_of_emotion]
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), "image\\surprise.png"))
            
            self.text_color = (255,255,0)
        self.image = pygame.transform.scale(self.image,(30,30))
        self.width, self.height = 30,30






        #text pour afficher les noms
        self.text = self.font.render(self.name, True, self.text_color)

        #font pour la vie
        self.font_hp = pygame.font.Font(None, 22)
        self.text_hp = self.font_hp.render("Vie:", True, (255,0,0))

        self.font_coins = pygame.font.Font(None, 20)
        self.text_coins = self.font_coins.render(f"{self.coins}$", True, (255,255,0))

        #le joueur commence avec deux projectiles
        self.create_new_projectile()
        self.create_new_projectile()

    def create_new_projectile(self):


        self.types_de_projectiles.append(Projectile(self.x + self.width/2, self.y+ self.height/2,self.text_color,random.randint(0,10),random.randint(100,1000),random.randint(3,10),random.randint(5,20)))
        #on utilise la classe projectile qui prend pour paramères: x, y, une liste de couleur, une vitesse, un cooldown, un radius et un damage

    def update(self,is_room_clear):
        if self.moving_left:
            if is_room_clear == False:
                if self.x > 0:
                    self.move_left()
            else:
              self.move_left()
        if self.moving_right:
            if is_room_clear == False:
                if self.x < screen_width - 20:
                    self.move_right()
            else:
                self.move_right()
        if self.moving_up:
            if is_room_clear == False:
                if self.y > 0:
                    self.move_up()
            else:
               self.move_up()
        if self.moving_down:
            if is_room_clear == False:
                if self.y < screen_height - 20:
                    self.move_down()
            else:
                self.move_down()

    def move_left(self):
        self.x -= self.speed

    def move_right(self):
        self.x += self.speed

    def move_up(self):
        self.y -= self.speed

    def move_down(self):
        self.y += self.speed

    def shoot(self,mouse_pos,projectiles):
        # vérifier si le temps depuis le dernier tir est supérieur ou égal à 1 seconde
        now = pygame.time.get_ticks()
        if now - self.last_shot >= self.types_de_projectiles[self.active_projectile_index].cooldown + self.additional_cooldown:
            # créer un projectile et le stocker dans la liste des projectiles
            projectiles.append(Projectile(self.x + self.width/2,self.y+ self.height/2,self.types_de_projectiles[self.active_projectile_index].color,self.types_de_projectiles[self.active_projectile_index].speed,self.types_de_projectiles[self.active_projectile_index].cooldown,self.types_de_projectiles[self.active_projectile_index].radius,self.types_de_projectiles[self.active_projectile_index].damage))
            # mettre à jour le temps du dernier tir
            projectiles[-1].set_direction(mouse_pos)
            self.last_shot = now
            self.switch_projectile()

    def Draw(self):
       screen.blit(self.image, (self.x, self.y))
       screen.blit(self.text, (self.x, self.y + 30))

    def Draw_hurt(self):
        if pygame.time.get_ticks() - self.time_of_the_hit >= 500:
            pygame.draw.rect(screen, (255,0,0), (self.x, self.y, self.width, self.height))
            self.time_of_the_hit = pygame.time.get_ticks()

    def draw_health_bar(self):
        screen.blit(self.text_hp, (20,screen_height -35))
        self.width_of_health_bar = self.hp/ self.max_hp * 150
        pygame.draw.rect(screen, (255,0,0), (0, screen_height-20, self.width_of_health_bar, 20))

    def draw_coins(self):

        self.text_coins = self.font_coins.render(f"Pieces emotionelles: {self.coins}$", True, (255,255,0))
        screen.blit(self.text_coins, (0,screen_height - 60))

    def switch_projectile(self):
        self.active_projectile_index += 1
        if self.active_projectile_index >= len(self.types_de_projectiles):
            self.active_projectile_index = 0

    def stop(self):
        self.moving_down = False
        self.moving_left = False
        self.moving_right = False
        self.moving_up = False

class Enemy:
    def __init__(self, x, y,hp,speed,damage):
        self.x = x
        self.y = y

        self.speed = speed
        self.start_of_the_stun = pygame.time.get_ticks()
        self.stun_lenght = speed * 250

        self.list_of_player = []

        self.hp = hp

        self.damage = damage



        self.radius = 10

        self.class_of_this_enemy = random.randint(1,10)
        if self.class_of_this_enemy == 1:   #elite
            self.hp += 20
            self.radius += 10
            self.stun_lenght = 250
            self.speed -= 1
            if self.speed == 0:
                self.speed = 1
            self.damage += 5
        elif self.class_of_this_enemy == 2: #scout
            self.hp -= 10
            if self.hp <= 0:
                self.hp = 1
            self.speed += 1
            self.radius -= 5
            self.damage -= 0.5
        elif self.class_of_this_enemy == 3: #shooter
            self.last_shot = pygame.time.get_ticks()
            self.speed_of_the_projectile = random.randint(int(self.speed/3),int(self.speed*2))
            self.radius_of_the_projectile = random.randint(int(self.radius/3),int(self.radius*2))
            self.cooldown = 1000
        elif self.class_of_this_enemy == 4: # dynamite placer
            self.last_shot = pygame.time.get_ticks()
            self.speed_of_the_projectile = 0
            self.radius_of_the_projectile = random.randint(int(self.radius/3),int(self.radius*2))
            self.hp -= 10
            if self.hp <= 0:
                self.hp = 1
            self.speed -= 1
            if self.speed == 0:
                self.speed = 1
            self.cooldown = 3000






    def act(self,player):
        # le temps où l'enemie ne peut pas bouger est égale à 250 fois sa vitesse
        if pygame.time.get_ticks() - self.start_of_the_stun >= self.stun_lenght:
            # mouvement vers le joueur
            dx = player.x - self.x
            dy = player.y - self.y
            dist = math.sqrt(dx ** 2 + dy ** 2)
            if dist != 0:
                self.x += dx * self.speed / dist
                self.y += dy * self.speed / dist

    def shoot(self,player,projectiles_list):
            now = pygame.time.get_ticks()
            if now - self.last_shot >= self.cooldown:
                # créer un projectile et le stocker dans la liste des projectiles
                projectiles_list.append(Projectile(self.x,self.y,(255,0,0),self.speed_of_the_projectile,1000,self.radius_of_the_projectile,self.damage))
                # mettre à jour le temps du dernier tir
                projectiles_list[-1].set_direction((player.x,player.y))
                self.last_shot = now

    def move_back(self,player):
        #mouvement à l'opposé du joueur
        dx = player.x - self.x
        dy = player.y - self.y
        dist = math.sqrt(dx ** 2 + dy ** 2)
        if dist != 0:
            self.x -= (dx * self.speed / dist) * 3
            self.y -= (dy * self.speed / dist) * 3

        self.start_of_the_stun = pygame.time.get_ticks()

    def draw(self):
        pygame.draw.circle(screen, (102,0,102), (int(self.x), int(self.y)), self.radius)

class Coin:
    def __init__(self, x, y,coin_value):
        self.x = x
        self.y = y
        self.coin_value = coin_value
        self.color = (255, 255, 0)
        self.radius = 10
        self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), "image\\coins.png"))


    def draw(self):
        screen.blit(self.image, (self.x, self.y))

class Projectile:
    def __init__(self, x, y,colors,speed,cooldown,radius,damage):
        self.x = x
        self.y = y
        self.radius = radius




        self.color = (colors[0], colors[1], colors[2])
        self.speed = speed
        self.direction = None
        self.cooldown = cooldown
        self.damage = damage

    def set_direction(self, mouse_pos):
        dx = mouse_pos[0] - self.x
        dy = mouse_pos[1] - self.y
        dist = math.sqrt(dx ** 2 + dy ** 2)
        if dist != 0:
            self.direction = (dx / dist, dy / dist)

    def move(self):
        if self.direction:
            self.x += self.speed * self.direction[0]
            self.y += self.speed * self.direction[1]
        else:
            # Le projectile ne bouge pas si sa direction n'est pas définie
            pass

    def draw(self):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)

class Room:
    def __init__(self,x,y,enemies_number,color, type_of_room,current_world):
        self.x = x
        self.y = y
        self.enemies_number = enemies_number
        self.color = []

        self.current_world = current_world

        self.portal = None
        for colors in color:
            self.color.append(colors)

        self.type_of_room = type_of_room
        if self.type_of_room <= 2:
            self.Is_room_clear = True
        else:
            self.Is_room_clear = False

        if self.type_of_room == 2:
            self.list_of_good = []
            for i in range(3):
                self.list_of_good.append(Trading_object(int(screen_width/4) + i * 80,screen_height/2,random.randint(int(5 + self.current_world * 10),int(20 + self.current_world * 10)),random.randint(1,6)))
        elif self.type_of_room == 1:
            if  random.randint(1,5) == 1:
                self.list_of_good = []
                self.list_of_good.append(Trading_object(int(screen_width/2),screen_height/2,random.randint(int(5 + self.current_world * 10),int(20 + self.current_world * 10)),random.randint(1,6)))




    def draw(self):
        screen.fill(self.color)

class Healbag:
    def __init__(self, x, y, heal_amount):
        self.x = x
        self.y = y
        self.heal_amount = heal_amount
        self.width = 10
        self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), "image\\healbag.png"))
        self.heal_given = 0

    def regenerate(self,player):
        for i in range(self.heal_amount):
            if player.hp < player.max_hp:
                player.hp += 1
                self.heal_given += 1
            else:
                break

    def draw(self,screen):
        screen.blit(self.image, (self.x, self.y))

class Trading_object:
    def __init__(self,x,y,price,type_d_objet):
        self.x = x
        self.y = y

        self.width = 20

        self.price = price
        self.type_d_objet = type_d_objet
        self.text_price = Text_render(None,20,f"Cout:{self.price}$",(255,255,0),self.x-10,self.y+20,1)
        if type_d_objet == 1:
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), "image\\random_projectile.png"))
        elif type_d_objet == 2:
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), "image\\random_player.png"))
        elif type_d_objet == 3:
            self.image =pygame.image.load(os.path.join(os.path.dirname(__file__), "image\\healbag.png"))
        elif type_d_objet == 4:
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), "image\\boost_max_hp.png"))
        elif type_d_objet == 5:
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), "image\\speed_boost.png"))
        elif type_d_objet == 6:
            self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), "image\\strenght_boost.png"))
        self.image = pygame.transform.scale(self.image,(30,30))
        self.width, self.height = 30,30
    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))
        self.text_price.draw()

class Text_render:
    def __init__(self,font_type,font_size,text,color,x,y,lifespan):
        self.font = pygame.font.Font(font_type, font_size)
        self.x = x
        self.y = y
        self.text_str = text
        self.text = self.font.render(text, True, color)
        self.life_spawn = pygame.time.get_ticks()
        self.lifespan = lifespan
        self.color =[]
        for colors in color:
            self.color.append(colors)

    def draw(self):
        self.text = self.font.render(self.text_str, True, self.color)
        screen.blit(self.text, (self.x,self.y))

class Button:
    def __init__(self, text, x, y, Font, size, text_color):
        
        self.font = pygame.font.Font(Font, size)
        self.text = self.font.render(text, True, text_color)
        self.width, self.height = self.font.size(text)
        self.width += 10
        self.height += 10
        self.rect = pygame.Rect(x, y, self.width, self.height)
        
        self.x = x
        self.y = y

    def draw(self):
        pygame.draw.rect(screen, (110, 110, 110), (self.x - 5, self.y - 5, self.width, self.height))
        screen.blit(self.text, (self.x,self.y))

    def is_clicked(self):
        if self.rect.collidepoint(pygame.mouse.get_pos()):
            return True
        else:
            return False

class Portal:
    def __init__(self):
        self.x = screen_width /2 - 50
        self.y = screen_height/2
        self.image = pygame.image.load(os.path.join(os.path.dirname(__file__), "image\\portal.png"))
        self.width = 40
        self.height = 40




    def draw(self,screen):
        screen.blit(self.image, (self.x, self.y))



class Game:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption("Jeu de tir")

        self.clock = pygame.time.Clock()

        self.taille_de_map_x = 3
        self.taille_de_map_y = 3
        self.index_restant = 8



        
        self.list_of_player = []
        self.current_player = 0
        self.list_of_player.append(Player(screen_width/2,screen_height/2,random.randint(-100,500),random.randint(10,30),random.randint(-4,4),random.randint(2,5),0))
        self.list_of_player.append(Player(screen_width/2,screen_height/2,random.randint(-100,500),random.randint(10,30),random.randint(-4,4),random.randint(2,5),3))

        
        self.coins_sound = pygame.mixer.Sound(os.path.join(os.path.dirname(__file__), "music\\coins_gained.wav"))
        self.shot_sound = pygame.mixer.Sound(os.path.join(os.path.dirname(__file__), "music\\gunshot.mp3"))
        self.shot_sound.set_volume(0.5)
        self.buy_sound = pygame.mixer.Sound(os.path.join(os.path.dirname(__file__), "music\\buy_sound.wav"))
        self.heal_sound = pygame.mixer.Sound(os.path.join(os.path.dirname(__file__), "music\\heal.mp3"))
        self.player_hurt_sound = pygame.mixer.Sound(os.path.join(os.path.dirname(__file__), "music\\player_hurt.wav"))
        self.enemy_hurt_sound = pygame.mixer.Sound(os.path.join(os.path.dirname(__file__), "music\\enemi_touched.wav"))
        self.enemy_hurt_sound.set_volume(0.4)
        self.game_over_sound = pygame.mixer.Sound(os.path.join(os.path.dirname(__file__), "music\\game_over.wav"))
        self.room_clear_sound = pygame.mixer.Sound(os.path.join(os.path.dirname(__file__), "music\\room_clear.mp3"))
        self.super_power_sound = pygame.mixer.Sound(os.path.join(os.path.dirname(__file__), "music\\super_power_sound.mp3"))
        self.portal_sound = pygame.mixer.Sound(os.path.join(os.path.dirname(__file__), "music\\portal_sound.mp3"))

        self.current_map_index = 0
        self.map = []
        self.map_color = []


        self.enemies = []
        self.enemies_color = []
        self.projectiles = []
        self.enemy_projectile = []
        self.coins = []
        self.healbag = []
        self.list_of_exengeable_good = []

        self.running = False

        self.list_maison = [pygame.image.load(os.path.join(os.path.dirname(__file__), "image\\maison.png")),pygame.image.load(os.path.join(os.path.dirname(__file__), "image\\maison_0.png")),pygame.image.load(os.path.join(os.path.dirname(__file__), "image\\maison_1.png"))]
        self.maison_index = 0

        self.text_list = []
        self.cooldown_power = pygame.time.get_ticks()
        self.cooldown_power_time = 6000
        


        self.pause = False
        self.start_menu = True

        self.portal = []
        self.current_world = 0
        self.current_place = Text_render(None,22,f"{self.current_world}-{self.current_map_index}",(255,255,255),0,0,1)

        self.create_map()
        
        self.volume_music = 1

    def create_text(self,font_type,font_size,text,color,x,y,lifespan):
        self.text_list.append(Text_render(font_type,font_size,text,color,x,y,lifespan))

    def create_map(self):
        self.map.clear()
        self.coins.clear()
        self.enemies.clear()
        self.projectiles.clear()
        self.list_of_exengeable_good.clear()

        self.map_color.clear()
        x = random.randint(100, 200)
        for i in range(3):
            self.map_color.append(x)



        self.map = [Room(0,0,0,self.map_color,1,self.current_world),Room(1, 0 ,random.randint(2,20),self.map_color,random.randint(1,7),self.current_world),Room(2, 0 ,random.randint(2,20),self.map_color,random.randint(1,7),self.current_world)]
        for ir in range(2):
            for irt in range(3):
                self.map.append(Room(0 + irt, 1 + ir,random.randint(2,20),self.map_color,random.randint(1,7),self.current_world))
        self.map[random.randint(1,len(self.map)-1)].portal = Portal()

    def create_player(self):
        self.list_of_name = ["Anger", "digust", "Calmness", "Sadness", "Happyness", "Surprise"]
                            #red, orange,violet,blue,vert, jaune
        

        if len(self.list_of_player) == 2:
            self.list_of_player.remove(self.list_of_player[0])
        self.list_of_player.append(Player(screen_width/2,screen_height/2,random.randint(-100,500),random.randint(10,30),random.randint(-4,4),random.randint(2,5),random.randint(0,len(self.list_of_name) - 1)))
        #la classe player a pour parametre: x, y, largeur, longueur , cooldown suplémentaire, vitesse, couleur:tableau , vie

    def create_coin(self, x, y):
        self.coins.append(Coin(x, y,random.randint(int(1 + self.current_world * 5),int(5 + self.current_world * 5))))

    def create_enemy(self):
        for ir in range (self.map[self.current_map_index].enemies_number):
            self.enemies.append(Enemy(random.randint(self.screen_width//4, int(self.screen_width * 0.75)), random.randint(200, 400), random.randint(int(10 + self.current_world * 10),int(20  + self.current_world * 10)),random.randint(int(1 + self.current_world * 0.5),int(4 + self.current_world * 0.5)),random.randint(int(1 + self.current_world * 5),int(5 + self.current_world * 5))))
            #la classe enemie prend x paramtères: x, y, list des joueurs, vie, couleur sous forme de tableau et la vitesse

    def create_healbag(self,x,y):
        self.healbag.append(Healbag(x, y,random.randint(int(5 + self.current_world * 5),int(10 + self.current_world * 5))))

    def clean_up(self):
        self.correction_player()
        self.text_list.clear()
        self.portal.clear()
        self.coins.clear()
        self.healbag.clear()
        self.projectiles.clear()
        self.list_of_exengeable_good.clear()
        self.enemy_projectile.clear()
        if self.map[self.current_map_index].Is_room_clear == False:
            self.create_enemy()
        else:
            if self.map[self.current_map_index].type_of_room == 2 and len(self.map[self.current_map_index].list_of_good) > 0:
                for goods in self.map[self.current_map_index].list_of_good:
                    self.list_of_exengeable_good.append(goods)
            if self.map[self.current_map_index].portal != None:
                self.portal.append(self.map[self.current_map_index].portal)

    def correction_player(self):


        if len(self.list_of_player) != 1:
            self.current_player += 1
            if self.current_player > len(self.list_of_player) - 1:
                self.current_player = 0



            self.list_of_player[self.current_player].moving_down = self.list_of_player[self.current_player-1].moving_down
            self.list_of_player[self.current_player].moving_up = self.list_of_player[self.current_player-1].moving_up
            self.list_of_player[self.current_player].moving_left = self.list_of_player[self.current_player-1].moving_left
            self.list_of_player[self.current_player].moving_right = self.list_of_player[self.current_player-1].moving_right
            self.list_of_player[self.current_player-1].stop()
            self.list_of_player[self.current_player].x = self.list_of_player[self.current_player-1].x
            self.list_of_player[self.current_player].y = self.list_of_player[self.current_player-1].y

    def reset(self):
        self.map.clear()
        self.list_of_player.clear()
        self.text_list.clear()
        self.portal.clear()
        self.coins.clear()
        self.healbag.clear()
        self.projectiles.clear()
        self.list_of_exengeable_good.clear()
        self.enemy_projectile.clear()
        self.enemies.clear()
        self.current_world = 0
        self.current_player = 0
        self.current_map_index = 0
        self.cooldown_power = pygame.time.get_ticks()




        self.current_player = 0
        self.list_of_player.append(Player(screen_width/2,screen_height/2,random.randint(-100,500),random.randint(10,30),random.randint(-4,4),random.randint(2,5),0))
        self.list_of_player.append(Player(screen_width/2,screen_height/2,random.randint(-100,500),random.randint(10,30),random.randint(-4,4),random.randint(2,5),3))
        self.create_map()


    def music_on(self):

        pygame.mixer.init()
        #chargement de la musique de fond
        pygame.mixer.music.load(os.path.join(os.path.dirname(__file__), "music\\kathmandu-132034.mp3"))
        pygame.mixer.music.set_volume(self.volume_music)
        # lecture de la musique en boucle
        pygame.mixer.music.play(-1)



    def run(self):
        self.running = False
        #début du jeu avec une boucle
        self.create_text(None,50,"La contre-attaque des émotions",(0,255,255),screen_width/4 -50,100,1)
        self.button = Button("Commencer?",350,300,None,50,(255,255,255))
        while self.start_menu:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.start_menu = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        if self.button.is_clicked():
                            self.running = True
                            self.start_menu = False
                            break
            screen.fill((50,50,50)) #au début de l'affichage
            #screen.blit(self.list_maison[self.maison_index],(250,screen_height/2 + 40))
            for text in self.text_list:
                text.draw()



            self.button.draw()  # à la fin
            self.clock.tick(20)
            pygame.display.flip()
        
        for i in range(2):
            self.maison_index += 1
            self.list_maison[self.maison_index] = pygame.transform.scale(self.list_maison[self.maison_index],(500,500))
            screen.fill((50,50,50))
            screen.blit(self.list_maison[self.maison_index],(200,40))
            pygame.display.flip()
            time.sleep(4.5)
            
        screen.fill((0,0,0))
        self.create_text(None,52,"Une fois dans la rue, Julie a subi",(255,255,255),100,40,1)
        self.text_list[-1].draw()
        pygame.display.flip()
        time.sleep(2.5)
        self.create_text(None,52,"Un étrange phénomène: ses émotions",(255,255,255),100,100,1)
        self.text_list[-1].draw()
        pygame.display.flip()
        time.sleep(2.5)
        self.create_text(None,52,"sont sortis et ce sont materlialisés",(255,255,255),100,180,1)
        self.text_list[-1].draw()
        pygame.display.flip()
        time.sleep(2.5)
        self.create_text(None,52,"devant elles pour la proteger",(255,255,255),100,260,1)
        self.text_list[-1].draw()
        pygame.display.flip()
        time.sleep(2.5)
        self.create_text(None,52,"des envahisseurs",(102,0,102),100,340,1)
        self.text_list[-1].draw()
        pygame.display.flip()
        time.sleep(2.5)
        self.text_list.clear()
        
        
        



        self.music_on()   #pour lancer la musique d'arriere plan
        self.button_resume = Button("Retour",400,300,None,40,(255,255,255))
        self.button_quit = Button("Quitter",400,400,None,40,(255,255,255))
        self.button_music_up = Button("+",0,100,None,40,(255,255,255))
        self.button_music_down = Button("-",100,100,None,40,(255,255,255))
        while self.running:
            if self.pause == False:
                # gestion des événements réels
                self.Did_the_player_use_key()

                
                # mise à jour du joueur, des ennemis et des projectiles
                self.update()
                #detection des collisions
                self.check_collisions()
                # affichage de l'écran
                if self.running:
                    self.draw()

                self.clock.tick(60)
            else:
                self.create_text(None,32,f"Volume:{int(self.volume_music * 100)} %",(255,255,255),0,0,1)
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.start_menu = False
                    elif event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_TAB:
                            self.pause = False
                    elif event.type == pygame.MOUSEBUTTONDOWN:
                        if event.button == 1:
                            if self.button_quit.is_clicked():
                                self.running = False
                            if self.button_resume.is_clicked():
                                self.pause = False
                            if self.button_music_down.is_clicked() and self.volume_music > 0:
                                self.volume_music -= 0.1
                            if self.button_music_up.is_clicked() and self.volume_music < 1:
                                self.volume_music += 0.1


                screen.fill((0,0,0))
                self.button_quit.draw()
                self.button_resume.draw()
                self.button_music_down.draw()
                self.button_music_up.draw()
                self.text_list[-1].draw()
                pygame.display.flip()
                self.clock.tick(20)

    def Did_the_player_use_key(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.list_of_player[self.current_player].moving_left = True
                elif event.key == pygame.K_RIGHT:
                    self.list_of_player[self.current_player].moving_right = True
                elif event.key == pygame.K_UP:
                    self.list_of_player[self.current_player].moving_up = True
                elif event.key == pygame.K_DOWN:
                    self.list_of_player[self.current_player].moving_down = True
                elif event.key == pygame.K_TAB:
                    self.pause = True

            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT:
                    self.list_of_player[self.current_player].moving_left = False
                elif event.key == pygame.K_RIGHT:
                    self.list_of_player[self.current_player].moving_right = False
                elif event.key == pygame.K_UP:
                    self.list_of_player[self.current_player].moving_up = False
                elif event.key == pygame.K_DOWN:
                    self.list_of_player[self.current_player].moving_down = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1 and pygame.time.get_ticks() - self.list_of_player[self.current_player].last_shot >= self.list_of_player[self.current_player].types_de_projectiles[self.list_of_player[self.current_player].active_projectile_index].cooldown + self.list_of_player[self.current_player].additional_cooldown:  # Clic gauche de la souris
                    self.list_of_player[self.current_player].shoot(pygame.mouse.get_pos(),self.projectiles)  #tire et change de projectile lors d'un tir
                    self.shot_sound.stop()
                    self.shot_sound.play()
                if event.button == 3 and pygame.time.get_ticks() - self.cooldown_power >= self.cooldown_power_time:
                    self.correction_player()
                    self.create_text(None,22,"Pouvoir utilisé",(0,255,0),self.list_of_player[self.current_player].x,self.list_of_player[self.current_player].y,500)
                    self.time_of_the_last_change = pygame.time.get_ticks()
                    self.cooldown_power = pygame.time.get_ticks()
                    self.super_power_sound.stop()
                    self.super_power_sound.play()

    def update(self):
        self.list_of_player[self.current_player].update(self.map[self.current_map_index].Is_room_clear)

        for text in self.text_list:
            for i in range(3):
                if text.color[i] >= 1:
                    text.color[i] -= 1  
            if pygame.time.get_ticks() - text.life_spawn >= text.lifespan:
                self.text_list.remove(text)

        for enemy in self.enemies:
            if enemy.class_of_this_enemy != 3:
                enemy.act(self.list_of_player[self.current_player])
                if enemy.class_of_this_enemy == 4:
                    enemy.shoot(self.list_of_player[self.current_player],self.enemy_projectile)
            else:
                enemy.shoot(self.list_of_player[self.current_player],self.enemy_projectile)



        for projectile in self.projectiles:
            projectile.move()
            if projectile.x < 0 or projectile.x > self.screen_width or projectile.y < 0 or projectile.y > self.screen_height:
                # supprimer le projectile s'il sort de l'écran
                self.projectiles.remove(projectile)

        for projectile in self.enemy_projectile:
            projectile.move()
            if projectile.x < 0 or projectile.x > self.screen_width or projectile.y < 0 or projectile.y > self.screen_height:
                # supprimer le projectile s'il sort de l'écran
                self.enemy_projectile.remove(projectile)

    def check_collisions(self):
        for enemy in self.enemies:
            distance = math.sqrt((enemy.x - self.list_of_player[self.current_player].x)**2 + (enemy.y - self.list_of_player[self.current_player].y)**2)
            if distance < enemy.radius + self.list_of_player[self.current_player].width / 2:
                # game over si le joueur touche un ennemi
                self.list_of_player[self.current_player].hp -= enemy.damage
                self.create_text(None,22,f"-{enemy.damage}",(255,0,0),(self.list_of_player[self.current_player].x + enemy.x) / 2,(self.list_of_player[self.current_player].y + enemy.y) / 2 ,750)
                self.player_hurt_sound.stop()
                self.player_hurt_sound.play()
                enemy.move_back(self.list_of_player[self.current_player])
                if self.list_of_player[self.current_player].hp <= 0:
                    self.game_over()
                    break
            # check collision si un projectile touche l'enemie
            for projectile in self.projectiles:
                distance = math.sqrt((enemy.x - projectile.x)**2 + (enemy.y - projectile.y)**2)
                if distance < enemy.radius + projectile.radius:
                    enemy.hp -= projectile.damage + self.list_of_player[self.current_player].additional_damage
                    self.create_text(None,22,f"-{projectile.damage + self.list_of_player[self.current_player].additional_damage}",(255,0,0),projectile.x,projectile.y ,550)
                    self.projectiles.remove(projectile)
                    if enemy.hp <= 0:
                        self.enemy_hurt_sound.stop()
                        self.enemy_hurt_sound.play()
                        xyt = random.randint(1,7)
                        if xyt  == 1:
                            self.create_coin(enemy.x, enemy.y)
                        elif xyt == 2:
                            self.create_healbag(enemy.x, enemy.y)

                        self.enemies.remove(enemy)
                        if len(self.enemies) == 0:
                            self.map[self.current_map_index].Is_room_clear = True
                            self.map[self.current_map_index].enemies_number = 0
                            self.enemy_projectile.clear()
                            self.projectiles.clear()
                            self.enemy_hurt_sound.stop()
                            self.room_clear_sound.stop()
                            self.room_clear_sound.play()
                            if self.map[self.current_map_index].portal != None:
                                self.portal.append(self.map[self.current_map_index].portal)

                            break

        for portal in self.portal:
            distance = math.sqrt((portal.x - self.list_of_player[self.current_player].x)**2 + (portal.y - self.list_of_player[self.current_player].y)**2)
            if distance < portal.width + self.list_of_player[self.current_player].width / 2:
                self.text_list.clear()
                self.portal.clear()
                self.coins.clear()
                self.healbag.clear()
                self.projectiles.clear()
                self.list_of_exengeable_good.clear()
                self.enemy_projectile.clear()
                self.create_map()
                self.portal_sound.stop()
                self.portal_sound.play()
                self.current_world += 1
                self.current_map_index = 0
                break

        for projectile in self.enemy_projectile:
            distance = math.sqrt((projectile.x - self.list_of_player[self.current_player].x)**2 + (projectile.y - self.list_of_player[self.current_player].y)**2)
            if distance < projectile.radius + self.list_of_player[self.current_player].width / 2:
                # game over si le joueur touche un ennemi
                self.list_of_player[self.current_player].hp -= projectile.damage
                self.create_text(None,22,f"-{projectile.damage}",(255,0,0),(self.list_of_player[self.current_player].x + projectile.x) / 2,(self.list_of_player[self.current_player].y + projectile.y) / 2 ,750)
                self.player_hurt_sound.stop()
                self.player_hurt_sound.play()
                self.enemy_projectile.remove(projectile)
                if self.list_of_player[self.current_player].hp <= 0:
                    self.game_over()
                    break


            # check collision avec les healbag

        for healbag in self.healbag:
            distance = math.sqrt((healbag.x - self.list_of_player[self.current_player].x)**2 + (healbag.y - self.list_of_player[self.current_player].y)**2)
            if distance < healbag.width + self.list_of_player[self.current_player].width / 2 and self.list_of_player[self.current_player].hp < self.list_of_player[self.current_player].max_hp:
                #distance < healbag.width(20 pixels) et player.width / 2
                healbag.regenerate(self.list_of_player[self.current_player])
                self.create_text(None,22,f"+{healbag.heal_given}",(255,0,0),healbag.x,healbag.y ,1000)
                self.healbag.remove(healbag)
                self.heal_sound.stop()
                self.heal_sound.play()

            # check collision avec les pièces

        for coin in self.coins:
            distance = math.sqrt((coin.x - self.list_of_player[self.current_player].x)**2 + (coin.y - self.list_of_player[self.current_player].y)**2)
            if distance < coin.radius + self.list_of_player[self.current_player].width / 2:
                self.list_of_player[self.current_player].coins += coin.coin_value
                self.create_text(None,22,f"+{coin.coin_value}",(255,255,0),coin.x,coin.y ,450)
                self.coins.remove(coin) # on retire la pièce de la liste
                self.coins_sound.stop()
                self.coins_sound.play()

            # check collision avec objet du marchand

        for exengeable_objet in self.list_of_exengeable_good:
            distance = math.sqrt((exengeable_objet.x - self.list_of_player[self.current_player].x)**2 + (exengeable_objet.y - self.list_of_player[self.current_player].y)**2)
            if distance < exengeable_objet.width + self.list_of_player[self.current_player].width / 2:

                if exengeable_objet.type_d_objet == 1 and self.list_of_player[self.current_player].coins >= exengeable_objet.price: #projectile
                    self.create_text(None,22,"Nouveau projectile",(255,255,255),exengeable_objet.x,exengeable_objet.y,1000)
                    self.list_of_player[self.current_player].coins -= exengeable_objet.price
                    self.list_of_player[self.current_player].create_new_projectile()# on crée un nouveau projectile
                    self.list_of_exengeable_good.remove(exengeable_objet) # on retire l'object de la liste
                    self.map[self.current_map_index].list_of_good.remove(exengeable_objet)
                    self.buy_sound.stop()
                    self.buy_sound.play()
                    continue
                elif exengeable_objet.type_d_objet == 2 and self.list_of_player[self.current_player].coins >= exengeable_objet.price:#player
                    self.create_text(None,22,"Nouvelle emotion",(255,255,255),exengeable_objet.x,exengeable_objet.y,1000)
                    self.list_of_player[self.current_player].coins -= exengeable_objet.price
                    self.create_player()# on crée un nouveau joueur

                    self.list_of_exengeable_good.remove(exengeable_objet) # on retire l'object de la liste
                    self.map[self.current_map_index].list_of_good.remove(exengeable_objet)
                    self.buy_sound.stop()
                    self.buy_sound.play()
                    continue
                elif exengeable_objet.type_d_objet == 3 and self.list_of_player[self.current_player].coins >= exengeable_objet.price:  #healbag
                    self.list_of_player[self.current_player].coins -= exengeable_objet.price
                    self.create_healbag(exengeable_objet.x,exengeable_objet.y)# on crée un healbag
                    self.list_of_exengeable_good.remove(exengeable_objet)# on retire l'object de la liste
                    self.map[self.current_map_index].list_of_good.remove(exengeable_objet)
                    self.buy_sound.stop()
                    self.buy_sound.play()
                    continue
                elif exengeable_objet.type_d_objet == 4 and self.list_of_player[self.current_player].coins >= exengeable_objet.price:  #max hp
                    self.list_of_player[self.current_player].coins -= exengeable_objet.price
                    self.add = random.randint(10,20)
                    self.list_of_player[self.current_player].max_hp += self.add
                    self.create_text(None,32,f"+{self.add} vie maximun",(255,0,0),exengeable_objet.x,exengeable_objet.y,750)
                    self.list_of_exengeable_good.remove(exengeable_objet)# on retire l'object de la liste
                    self.map[self.current_map_index].list_of_good.remove(exengeable_objet)
                    self.buy_sound.stop()
                    self.buy_sound.play()
                    continue
                elif exengeable_objet.type_d_objet == 5 and self.list_of_player[self.current_player].coins >= exengeable_objet.price:  #speed
                    self.list_of_player[self.current_player].coins -= exengeable_objet.price
                    self.create_text(None,32,"+0,5 vitesse",(0,0,255),exengeable_objet.x,exengeable_objet.y,750)
                    self.list_of_player[self.current_player].speed += 0.5
                    self.list_of_exengeable_good.remove(exengeable_objet)# on retire l'object de la liste
                    self.map[self.current_map_index].list_of_good.remove(exengeable_objet)
                    self.buy_sound.stop()
                    self.buy_sound.play()
                    continue
                elif exengeable_objet.type_d_objet == 6 and self.list_of_player[self.current_player].coins >= exengeable_objet.price:  #damage
                    self.list_of_player[self.current_player].coins -= exengeable_objet.price
                    self.create_text(None,32,"+1 degat",(255,0,0),exengeable_objet.x,exengeable_objet.y,750)
                    self.list_of_player[self.current_player].additional_damage += 1
                    self.list_of_exengeable_good.remove(exengeable_objet)# on retire l'object de la liste
                    self.map[self.current_map_index].list_of_good.remove(exengeable_objet)
                    self.buy_sound.stop()
                    self.buy_sound.play()
                    continue







            # check collision avec le bord de l'écran

        self.Is_player_changing_room()

    def Is_player_changing_room(self):
        if self.list_of_player[self.current_player].x >= screen_width - 10:
            for maps in self.map:
                if maps.x == self.map[self.current_map_index].x + 1 and maps.y == self.map[self.current_map_index].y and self.map[self.current_map_index].Is_room_clear == True:
                    self.current_map_index += 1
                    self.list_of_player[self.current_player].x = 20
                    self.clean_up()
                    break
                else:
                    self.list_of_player[self.current_player].x -= 20

        if self.list_of_player[self.current_player].x <= -10:
            for maps in self.map:
                if maps.x == self.map[self.current_map_index].x - 1 and maps.y == self.map[self.current_map_index].y and self.map[self.current_map_index].Is_room_clear == True:
                    self.current_map_index -= 1
                    self.list_of_player[self.current_player].x = screen_width - 20
                    self.clean_up()
                    break
                else:
                    self.list_of_player[self.current_player].x += 20
        if self.list_of_player[self.current_player].y >= screen_height - 10:
            for maps in self.map:
                if maps.x == self.map[self.current_map_index].x and maps.y == self.map[self.current_map_index].y + 1 and self.map[self.current_map_index].Is_room_clear == True:
                    self.current_map_index += 3
                    self.list_of_player[self.current_player].y = 20
                    self.clean_up()
                    break
                else:
                    self.list_of_player[self.current_player].y -= 20

        if self.list_of_player[self.current_player].y <= -10:
            for maps in self.map:
                if maps.x == self.map[self.current_map_index].x and maps.y == self.map[self.current_map_index].y - 1 and self.map[self.current_map_index].Is_room_clear == True:
                    self.current_map_index -= 3
                    self.list_of_player[self.current_player].y = screen_height - 20

                    self.clean_up()
                    break
                else:
                    self.list_of_player[self.current_player].y += 20

    def draw(self):
        self.map[self.current_map_index].draw() #toujours mettre ça avant tous le monde
        

        self.current_place = Text_render(None,22,f"Niveau:{self.current_world}-{self.current_map_index}",(255,255,255),0,0,1)
        self.current_place.draw()


        if self.portal != 0:
            for portal in self.portal:
                portal.draw(screen)

        for enemy in self.enemies:
            enemy.draw()
        for projectile in self.projectiles:
            projectile.draw()
        for projectile in self.enemy_projectile:
            projectile.draw()
        for coin in self.coins:
            coin.draw()
        for healbag in self.healbag:
            healbag.draw(screen)
        for exegeable_good in self.list_of_exengeable_good:
            exegeable_good.draw(screen)
        for text in self.text_list:
            text.draw()

        self.width_of_the_cooldown_bar = max(pygame.time.get_ticks()/40.5 - self.cooldown_power/40.5 ,0)
        if self.width_of_the_cooldown_bar > 150:
            self.width_of_the_cooldown_bar = 150
        pygame.draw.rect(screen, (0,255,0), (0, screen_height-40, self.width_of_the_cooldown_bar, 20)) #cooldown bar
        self.list_of_player[self.current_player].Draw()
        self.list_of_player[self.current_player].draw_coins()
        self.list_of_player[self.current_player].draw_health_bar()
        if self.list_of_player[self.current_player].hp < self.list_of_player[self.current_player].max_hp:
            self.list_of_player[self.current_player].Draw_hurt()


        pygame.display.flip()

    def game_over(self):
        self.game_over_sound.play()
        self.text_list.clear()
        self.create_text(None, 32,"Tu as perdu une partie de toi",(255,0,0),screen_width/3,screen_height/2,1)
        self.button_continue = Button("Recommencer",400,500,None,40,(255,255,255))
        self.Is_game_over = True
        while self.Is_game_over:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.start_menu = False
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        if self.button_quit.is_clicked():
                            self.running = False
                            self.Is_game_over = False
                            break
                        if self.button_continue.is_clicked():
                            self.reset()
                            self.Is_game_over = False
                            break
            if self.Is_game_over:
                screen.fill((0,0,0))

                self.final_coins = 0
                for player in self.list_of_player:
                    self.final_coins += player.coins
                self.create_text(None, 32,f"Nombre de pieces ramassées:{self.final_coins}",(255,0,0),screen_width/3,screen_height/2 + 40,1)


                for text in self.text_list:
                    text.draw()
                self.button_quit.draw()
                self.button_continue.draw()
                pygame.display.flip()





game = Game(800, 600)
game.run()
pygame.quit()