
#from logger import log_state
from logger import *
from constants import *
#from player import Player
from player import *
from asteroid import Asteroid
from asteroidfield import AsteroidField
import pygame
import sys

def main():
    # initialize the pygame module
    pygame.init()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    atrerofield = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (atrerofield, updatable)


    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    the_clock = pygame.time.Clock()
    dt = 0
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    thePlayer = Player(x,y)
    theastField = AsteroidField()
    
    while True:
        dt = the_clock.tick(60) / 1000
        updatable.update(dt)
        for item in asteroids:
            if item.collides_with(thePlayer):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        for items in drawable:
            items.draw(screen)
        pygame.display.flip()
        #print(dt)
    print(f"Starting Asteroids")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
