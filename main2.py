from pygame import *

# Base class for all sprites
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

# Player (controlled by keyboard)
class Player(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_y_speed, player_x_speed):
        super().__init__(player_image, player_x, player_y, size_x, size_y)
        self.y_speed = player_y_speed
        self.x_speed = player_x_speed

    def update(self):
        if packman.rect.x <= win_width - 80 and packman.x_speed > 0 or packman.rect.x >= 0 and packman.x_speed <0:
            self.rect.x += self.x_speed
        platform_touched = sprite.spritecollide(self, wall, False)
        if self.x_speed > 0:
            for p in platform_touched:
                self.rect.right = min(self.rect.right, p.rect.left)
        elif self.x_speed < 0:
            for p in platform_touched:
                self.rect.left = max(self.rect.left, p.rect.right)
        if packman.rect.y <= win_height - 80 and packman.y_speed > 0 or packman.rect.y >= 0 and packman.y_speed < 0:
            self.rect.y += self.y_speed
        platform_touched = sprite.spritecollide(self, wall, False)
        if self.y_speed > 0:
            for p in platform_touched:
                self.rect.bottom = min(self.rect.bottom, p.rect.top)
        elif self.y_speed < 0:
            for p in platform_touched:
                self.rect.top = max(self.rect.top, p.rect.bottom)

    def fire(self):
        # Create bullet
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, 15, 20, 15)
        bullets.add(bullet)


# Enemy (moves left and right)
class Enemy(GameSprite):
    side = "left"

    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__(player_image, player_x, player_y, size_x, size_y)
        self.speed = player_speed
      
    def update(self):
        if self.rect.x <= 420:  # left boundary
            self.side = "right"
        if self.rect.x >= win_width - 85:  # right boundary
            self.side = "left"

        # Move enemy
        if self.side == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed
class Enemy1(GameSprite):
    side = "up"

    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed, top_limit, bottom_limit):
        super().__init__(player_image, player_x, player_y, size_x, size_y)
        self.speed = player_speed
        self.top_limit = top_limit
        self.bottom_limit = bottom_limit
    def update(self):
        if self.rect.y <= self.top_limit:  # left boundary
            self.side = "down"
        if self.rect.y >= self.bottom_limit:  # right boundary
            self.side = "up"

        # Move enemy
        if self.side == "up":
            self.rect.y -= self.speed
        else:
            self.rect.y += self.speed
    def reset_position(self):
        self.rect.x = self.rect.x
        self.rect.y = self.rect.y
 
        



# Bullet
class Bullet(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__(player_image, player_x, player_y, size_x, size_y)
        self.speed = player_speed

    def update(self):
        self.rect.x += self.speed
        if self.rect.x > win_width + 10:  # remove bullet when off screen
            self.kill()


# Window setup
win_width = 700
win_height = 500
display.set_caption("Maze")
window = display.set_mode((win_width, win_height))
back = ('galaxy.jpg')

# Sprite groups
black = (0, 0, 0)
bg = (0,255,255)
barriers = sprite.Group()
barriers2 = sprite.Group()
barriers3 = sprite.Group()
bullets = sprite.Group()
monsters = sprite.Group()
monsters1 = sprite.Group()
monsters2 = sprite.Group()


# Walls
w1 = GameSprite('wall.png', win_width / 2 - win_width / 3, win_height / 2, 300, 50)
w2 = GameSprite('wall.png', 370, 100, 50, 400)
barriers.add(w1, w2)
w2 = GameSprite('wall.png', win_width//5, 0, 50, win_height - 80)
w3 = GameSprite('wall.png', win_width * 2.5 // 4, 0, 50, win_height - 80)
barriers2.add(w2,w3)
# LEFT vertical wall
w4 = GameSprite("wall.png", 100, 0, 50, win_height - 80)
# RIGHT vertical wall
w5 = GameSprite("wall.png", win_width - 50, 0, 50, win_height)
# Top wall, shorter so it doesn’t touch the right border
w6 = GameSprite("wall.png", 100, 0, win_width - 350, 50)
# Stub wall, positioned exactly at the end of w6 so they connect
w7 = GameSprite("wall.png", 100 + (win_width - 400), 0, 50, 150)
# Middle horizontal wall (right part)
w9 = GameSprite("wall.png", 250, 250, 405, 50)
barriers3.add(w4,w5,w6,w7,w9)
# Create player, enemies, goal
packman = Player('spaceship.png', 5, win_height - 80, 80, 80, 0, 0)
monster = Enemy('enemy.png', win_width - 80, 200, 80, 80,5)
monster2 = Enemy('enemy.png', win_width - 80, 25, 80, 80,5)
monster3 = Enemy1('enemy.png', win_width - 180, win_height - 120, 80, 80,5, 320, 420)
monster4 = Enemy1('enemy.png', 200, win_height - 120, 80, 80,5,320, 420)
monster5 = Enemy1("enemy.png", 325, 120, 70, 70,5,50,185)
monster6 = Enemy("enemy.png", 450, 75, 70, 70,5)
monster7 = Enemy1("enemy.png", 150, 300, 70, 70,5,320,420)


final_sprite = GameSprite('galaxy.png', win_width - 85, win_height - 100, 80, 80)
final_sprite2 = GameSprite('galaxy.png', win_width - 85, win_height - 500, 80, 80)
final_sprite3 = GameSprite('galaxy.png', win_width - 135, win_height - 500, 80, 80)

monsters.add(monster, monster2)
monsters1.add(monster3, monster4)
monsters2.add(monster5,monster6,monster7)

# Game state

def show_message(text):
    font.init()
    my_font = font.SysFont('Arial', 50,)
    message = my_font.render(text, True,(255,255,0))
    window.fill(black)
    window.blit(message, (0,0))
    display.update()
    time.delay(2000)

finish = False
run = True
level = 1

# Main game loop
while level != 4:
    time.delay(50)  # game speed
    img = image.load(back)
    window.blit(transform.scale(img, (win_width, win_height)),(0,0))
    # Event handling
    for e in event.get():
        if e.type == QUIT:
            level += 2
        elif e.type == KEYDOWN:
            if e.key == K_LEFT:
                packman.x_speed = -5
            elif e.key == K_RIGHT:
                packman.x_speed = 5
            elif e.key == K_UP:
                packman.y_speed = -5
            elif e.key == K_DOWN:
                packman.y_speed = 5
            elif e.key == K_SPACE:
                packman.fire()
        elif e.type == KEYUP:
            if e.key in [K_LEFT, K_RIGHT]:
                packman.x_speed = 0
            elif e.key in [K_UP, K_DOWN]:
                packman.y_speed = 0
    if level == 1:
        enemy = monsters
    elif level == 2:
        enemy = monsters1
    elif level == 3:
        enemy = monsters2
    if level == 1:
        wall = barriers
    elif level == 2:
        wall = barriers2
    elif level == 3:
        wall = barriers3
    if level == 1:
        end = final_sprite
    elif level == 2:
        end = final_sprite2
    elif level == 3:
        end = final_sprite3
    
    if level == 1:
        if finish != True:
            if sprite.collide_rect(packman, end):
                show_message('Level 1 Finished!')
                level += 1
                packman.rect.x, packman.rect.y= 25,25
                continue
            if sprite.spritecollide(packman, enemy, True):
                finish = True
                show_message('You lose..')
                level == 4
                break
        if not finish:


                # Update game objects
            packman.update()
            bullets.update()
            enemy.update()

                # Draw everything
            packman.reset()
            bullets.draw(window)
            wall.draw(window)
            enemy.draw(window)
            end.reset()
    if level == 2:
        if finish != True:
            if sprite.collide_rect(packman, end):
                show_message('Level 2 finished!')
                level += 1
                packman.rect.x, packman.rect.y= 0,0
                continue
            if sprite.spritecollide(packman, enemy, True):
                finish = True
                show_message('You lose...')
                level == 4
                break
        if not finish:


                # Update game objects
            packman.update()
            bullets.update()
            enemy.update()

                # Draw everything
            packman.reset()
            bullets.draw(window)
            wall.draw(window)
            enemy.draw(window)
            end.reset()
    if level == 3:
        if finish != True:
            if sprite.collide_rect(packman, end):
                finish = True
                show_message('You win!!')
                level == 4
                break
            if sprite.spritecollide(packman, enemy, True):
                finish = True
                show_message('You lose...')
                level == 4
                break
        if not finish:


                # Update game objects
            packman.update()
            bullets.update()
            enemy.update()

                # Draw everything
            packman.reset()
            bullets.draw(window)
            wall.draw(window)
            enemy.draw(window)
            end.reset()
        # Collisions
    if level ==1:
        sprite.groupcollide(monsters, bullets, True, True)
    elif level == 2:
        sprite.groupcollide(monsters1, bullets, True, True)
    elif level == 3:
        sprite.groupcollide(monsters2, bullets, True, True)
    sprite.groupcollide(bullets, wall, True, False)
    
    display.update()