import pygame
import random
import os

# Always run from this script's folder
os.chdir(os.path.dirname(__file__))

pygame.init()
pygame.mixer.init()
pygame.mixer.set_num_channels(32)

# BORDERLESS FULLSCREEN
screen = pygame.display.set_mode((0, 0), pygame.NOFRAME)
WIDTH, HEIGHT = screen.get_size()

pygame.display.set_caption("Advanced Python Shooter")

clock = pygame.time.Clock()

# ================= SCALE SETTINGS =================

PLAYER_SIZE = (96, 96)
ENEMY_SIZE = (96, 96)
BULLET_SIZE = (32, 64)
ENEMY_BULLET_SIZE = (32, 64)
GIFT_SIZE = (72, 72)
EXPLOSION_SIZE = (220, 220)
HEALTH_GIFT_SIZE = (72, 72)

# ================= LOAD IMAGES =================

player_img = pygame.transform.scale(
    pygame.image.load("player.png").convert_alpha(), PLAYER_SIZE
)

enemy_img = pygame.transform.scale(
    pygame.image.load("enemy.png").convert_alpha(), ENEMY_SIZE
)

bullet_img = pygame.transform.scale(
    pygame.image.load("bullet.png").convert_alpha(), BULLET_SIZE
)

enemy_bullet_img = pygame.transform.scale(
    pygame.image.load("enemy_bullet.png").convert_alpha(),
    ENEMY_BULLET_SIZE
)

powerup_img = pygame.transform.scale(
    pygame.image.load("gift.png").convert_alpha(), GIFT_SIZE
)

health_img = pygame.transform.scale(
    pygame.image.load("health.png").convert_alpha(),
    HEALTH_GIFT_SIZE
)

bg_img = pygame.transform.scale(
    pygame.image.load("background.png"), (WIDTH, HEIGHT)
)

explosion_img = pygame.transform.scale(
    pygame.image.load("explosion.png").convert_alpha(),
    EXPLOSION_SIZE
)

# ================= LOAD SOUNDS =================

shoot_sound = pygame.mixer.Sound("shoot.wav")
shoot_sound.set_volume(0.6)

explosion_sound = pygame.mixer.Sound("explosion.wav")
explosion_sound.set_volume(1.5)

countdown_sound = pygame.mixer.Sound("countdown.wav")
countdown_sound.set_volume(0.9)

gameover_sound = pygame.mixer.Sound("gameover.wav")
gameover_sound.set_volume(1.0)

powerup_sound = pygame.mixer.Sound("powerup.wav")
powerup_sound.set_volume(0.9)

heal_sound = pygame.mixer.Sound("heal.wav")
heal_sound.set_volume(0.9)

pygame.mixer.music.load("music.mp3")
pygame.mixer.music.set_volume(0.4)

font = pygame.font.SysFont("Arial", 42, bold=True)

# ================= START COUNTDOWN =================

def start_countdown():

    title_font = pygame.font.SysFont("Arial", 80, bold=True)
    number_font = pygame.font.SysFont("Arial", 200, bold=True)

    title = title_font.render("Game starts in", True, (255,255,255))

    for number in ["3", "2", "1"]:

        countdown_sound.play()

        screen.blit(bg_img, (0, 0))

        screen.blit(
            title,
            (WIDTH//2 - title.get_width()//2,
             HEIGHT//2 - 220)
        )

        number_text = number_font.render(number, True, (255,255,255))

        screen.blit(
            number_text,
            (WIDTH//2 - number_text.get_width()//2,
             HEIGHT//2 - number_text.get_height()//2)
        )

        pygame.display.update()
        pygame.time.delay(1000)

    # GO screen (no tick sound here)
    screen.blit(bg_img, (0, 0))

    go_text = number_font.render("GO", True, (255,255,255))

    screen.blit(
        go_text,
        (WIDTH//2 - go_text.get_width()//2,
         HEIGHT//2 - go_text.get_height()//2)
    )

    pygame.display.update()
    pygame.time.delay(600)

# ================= GAME OVER SCREEN =================

def game_over_screen():

    pygame.mixer.music.stop()
    gameover_sound.play()

    title_font = pygame.font.SysFont("Arial", 140, bold=True)

    while True:

        screen.fill((0, 0, 0))

        title = title_font.render("GAME OVER", True, (255, 0, 0))

        restart_text = font.render(
            "Press R to Restart", True, (255,255,255)
        )

        exit_text = font.render(
            "Press ESC to Exit", True, (255,255,255)
        )

        screen.blit(
            title,
            (WIDTH//2 - title.get_width()//2,
             HEIGHT//2 - 180)
        )

        screen.blit(
            restart_text,
            (WIDTH//2 - restart_text.get_width()//2,
             HEIGHT//2)
        )

        screen.blit(
            exit_text,
            (WIDTH//2 - exit_text.get_width()//2,
             HEIGHT//2 + 90)
        )

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    exit()

                if event.key == pygame.K_r:

                    pygame.mixer.music.play(-1)
                    return

# ================= PLAYER =================

class Player:

    def __init__(self):

        self.image = player_img
        self.x = WIDTH // 2
        self.y = HEIGHT - 140
        self.health = 100

    def move(self):

        mouse_x = pygame.mouse.get_pos()[0]
        self.x = mouse_x - PLAYER_SIZE[0]//2

        if self.x < 0:
            self.x = 0

        if self.x > WIDTH - PLAYER_SIZE[0]:
            self.x = WIDTH - PLAYER_SIZE[0]

    def draw(self):

        screen.blit(self.image, (self.x, self.y))

# ================= BULLET =================

class Bullet:

    def __init__(self, x, y):

        self.image = bullet_img
        self.x = x
        self.y = y
        self.speed = 10

    def move(self):

        self.y -= self.speed

    def draw(self):

        screen.blit(self.image, (self.x, self.y))

# ================= ENEMY =================

class Enemy:

    def __init__(self, speed_boost):

        self.image = enemy_img
        self.x = random.randint(0, WIDTH - ENEMY_SIZE[0])
        self.y = random.randint(-120, -60)
        self.speed = random.uniform(2, 3) + speed_boost

    def move(self):

        self.y += self.speed

    def draw(self):

        screen.blit(self.image, (self.x, self.y))

# ================= ENEMY BULLET =================

class EnemyBullet:

    def __init__(self, x, y):

        self.image = enemy_bullet_img
        self.x = x
        self.y = y
        self.speed = 6

    def move(self):

        self.y += self.speed

    def draw(self):

        screen.blit(self.image, (self.x, self.y))

# ================= POWERUP =================

class PowerUp:

    def __init__(self, x, y):

        self.image = powerup_img
        self.x = x
        self.y = y
        self.speed = 2

    def move(self):

        self.y += self.speed

    def draw(self):

        screen.blit(self.image, (self.x, self.y))

# ================= HEALTH GIFT =================

class HealthGift:

    def __init__(self, x, y):

        self.image = health_img
        self.x = x
        self.y = y
        self.speed = 2

    def move(self):

        self.y += self.speed

    def draw(self):

        screen.blit(self.image, (self.x, self.y))

# ================= GAME VARIABLES =================

player = Player()

bullets = []
enemy_bullets = []
enemies = []
powerups = []
health_gifts = []

score = 0
lives = 3
weapon_level = 1

enemy_speed_boost = 0
bg_y = 0

running = True

# ================= UI FUNCTIONS =================

def draw_health():
    pygame.draw.rect(screen,(255,0,0),(20,20,player.health*3,30))

def show_score():
    screen.blit(font.render(f"Score: {score}",True,(255,255,255)),(WIDTH-320,20))

def show_lives():
    screen.blit(font.render(f"Lives: {lives}",True,(255,255,255)),(WIDTH-320,70))

def show_weapon_level():
    screen.blit(font.render(f"Weapon Level: {weapon_level}",True,(0,255,255)),(20,70))

# START COUNTDOWN
start_countdown()

# START MUSIC AFTER COUNTDOWN
pygame.mixer.music.play(-1)

# ================= MAIN LOOP =================

while running:

    clock.tick(60)

    enemy_speed_boost=min(score*0.02,4)

    bg_y+=1

    screen.blit(bg_img,(0,bg_y-HEIGHT))
    screen.blit(bg_img,(0,bg_y))

    if bg_y>=HEIGHT:
        bg_y=0

    for event in pygame.event.get():
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_ESCAPE:
                pygame.quit()
                exit()

    if pygame.mouse.get_pressed()[0]:

        if len(bullets)<10*weapon_level:

            shoot_sound.play()

            if weapon_level==1:
                bullets.append(Bullet(player.x+48,player.y))

            elif weapon_level==2:
                bullets.append(Bullet(player.x+20,player.y))
                bullets.append(Bullet(player.x+72,player.y))

            else:
                bullets.append(Bullet(player.x+8,player.y))
                bullets.append(Bullet(player.x+48,player.y))
                bullets.append(Bullet(player.x+88,player.y))

    player.move()

    if random.randint(1,40)==1:
        enemies.append(Enemy(enemy_speed_boost))

    for bullet in bullets[:]:
        bullet.move()
        bullet.draw()
        if bullet.y<0:
            bullets.remove(bullet)

    for enemy in enemies[:]:

        enemy.move()
        enemy.draw()

        if random.randint(1,120)==1:
            enemy_bullets.append(EnemyBullet(enemy.x+36,enemy.y+70))

        if abs(enemy.x-player.x)<60 and abs(enemy.y-player.y)<60:
            player.health-=20
            enemies.remove(enemy)

        if enemy.y>HEIGHT:
            enemies.remove(enemy)

    for bullet in enemy_bullets[:]:

        bullet.move()
        bullet.draw()

        if bullet.y>HEIGHT:
            enemy_bullets.remove(bullet)

        if abs(bullet.x-player.x)<60 and abs(bullet.y-player.y)<60:

            player.health-=10

            if weapon_level>1:
                weapon_level-=1

            enemy_bullets.remove(bullet)

    for enemy in enemies[:]:

        for bullet in bullets[:]:

            if abs(enemy.x-bullet.x)<60 and abs(enemy.y-bullet.y)<60:

                explosion_sound.play()

                screen.blit(explosion_img,(enemy.x,enemy.y))

                enemies.remove(enemy)
                bullets.remove(bullet)

                score+=1

                if random.randint(1,8)==1:
                    powerups.append(PowerUp(enemy.x,enemy.y))

                if random.randint(1,10)==1:
                    health_gifts.append(HealthGift(enemy.x,enemy.y))

                break

    for gift in powerups[:]:

        gift.move()
        gift.draw()

        if abs(gift.x-player.x)<60 and abs(gift.y-player.y)<60:

            if weapon_level<3:
                weapon_level+=1
                powerup_sound.play()

            powerups.remove(gift)

    for health in health_gifts[:]:

        health.move()
        health.draw()

        if abs(health.x-player.x)<60 and abs(health.y-player.y)<60:

            player.health=min(100,player.health+20)
            heal_sound.play()

            health_gifts.remove(health)

    player.draw()

    draw_health()
    show_score()
    show_lives()
    show_weapon_level()

    pygame.display.update()

    if player.health<=0:

        lives-=1

        if lives>0:
            player.health=100

        else:

            game_over_screen()

            player.health=100
            weapon_level=1
            score=0
            lives=3

            bullets.clear()
            enemies.clear()
            enemy_bullets.clear()
            powerups.clear()
            health_gifts.clear()