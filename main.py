import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroids import Asteroid
from asteroidfield import AsteroidField    
from shot import Shot
import sys



def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(x=SCREEN_WIDTH/2, y=SCREEN_HEIGHT/2, )
    game_is_on = True
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    asteroid_field = AsteroidField()
    asteroid_field.spawn(30, pygame.Vector2(100, 100), pygame.Vector2(50, 0))
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
   
    while game_is_on:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        dt = clock.tick(60)/1000
        screen.fill("black")
        for group_item in drawable:
            group_item.draw(screen)
        updatable.update(dt)
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit", player_pos = (player.position.x, player.position.y), asteroid_pos = (asteroid.position.x, asteroid.position.y))
                game_is_on = False  
                sys.exit
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot", shot_pos = (shot.position.x, shot.position.y), asteroid_pos = (asteroid.position.x, asteroid.position.y))
                    asteroid.split()
                    shot.kill()
        
        pygame.display.flip()

        
        
        # print(clock.tick())

  

if __name__ == "__main__":
    main()
