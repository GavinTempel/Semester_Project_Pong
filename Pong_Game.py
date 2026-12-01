import pygame 
import random

pygame.init()
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong Game") #give the game a title, it looks nice
clock = pygame.time.Clock() # clock object to control the frame rate of the game
WHITE = (255, 255, 255) # RGB color for white
BLACK = (0, 0, 0) # RGB color for black
font = pygame.font.SysFont(None, 64) # font object to render text on the screen

MAX_SPEED = 11 # constant maximum speed of the ball

class Paddle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 20
        self.height = 100
        self.speed = 8
        #for player one to move up and down w/ w and s keys
    def draw(self, screen): #draw the paddle on the screen
        pygame.draw.rect(screen, WHITE, (self.x, self.y, self.width, self.height))
    def get_rect(self): #get the rectangle of the paddle for collision detection
        return pygame.Rect(self.x, self.y, self.width, self.height)
class Ball:
    def __init__(self):
        self.radius = 10
        self.reset()
    def reset(self):
        self.x = WIDTH // 2 #reset the x of the ball to the center of the screen w/ floor division to get an integer value
        self.y = HEIGHT // 2 #reset the y of the ball to the center of the screen w/ floor division to get an integer value
        direction = random.choice([-1, 1]) #randomly choose a direction for the ball to go in
        self.dx = direction * 4 #the x speed of the ball to 5 in the chosen direction
        self.dy = random.choice([-3,-2,2,3]) #the y speed of the ball will be randomly chosen from the list of possible values
    def move(self):
        self.x += self.dx
        self.y += self.dy
    def draw(self, screen):
        pygame.draw.circle(screen, WHITE, (int(self.x), int(self.y)), self.radius) #casted as int because pygame.draw.circle() requires integer values for the position of the circle
    def get_rect(self):
        return pygame.Rect(self.x - self.radius, self.y - self.radius, self.radius * 2, self.radius * 2) #return a rectangle that surrounds the ball for collision detection (cannot be circle) 
# CREATE THE OBJECTS FOR THE PADDLES AND BALL
paddle1 = Paddle(50, HEIGHT // 2 - 50) #create the first paddle object for player one
paddle2 = Paddle(WIDTH - 70, HEIGHT // 2 - 50) #create the second paddle object for player two
ball = Ball() #create the ball object
player1_score = 0 #initialize the score for player one
player2_score = 0 #initialize the score for player two
running = True #boolean variable to control the game loop
game_started = False #boolean variable to control the start of the game
serve_time = 0 #initialize a variable to keep track of the time since the last serve (added for delay after a point is scored)

while running: #game loop
    clock.tick(60) #game tick rate of 60 frames per second

    for event in pygame.event.get(): #event loop to handle user input and window events, typical loop in pygame
        if event.type == pygame.QUIT: #if the user clicks the close button on the window
            running = False 
        if event.type == pygame.KEYDOWN: #if the user presses a key
            if event.key == pygame.K_SPACE: #if the user presses the space bar
                game_started = True #start the game
    keys = pygame.key.get_pressed() #get the state of all keyboard keys

    #Player 1 controls
    if keys[pygame.K_w]:
        paddle1.y -= paddle1.speed # going up is negative in pygame because the top of the screen is y = 0, and you go down as y increases
    if keys[pygame.K_s]:
        paddle1.y += paddle1.speed
    #Player 2 controls
    if keys[pygame.K_UP]: #for player two to move up and down w/ up and down arrow keys
        paddle2.y -= paddle2.speed
    if keys[pygame.K_DOWN]:
        paddle2.y += paddle2.speed
    #MAINTAIN THE PADDLES WITHIN THE SCREEN BOUNDS (didnt consider this one)
    paddle1.y = max(0, min(paddle1.y, HEIGHT - paddle1.height)) #sets a max and min value for the y position of the paddle to keep it within the screen bounds
    paddle2.y = max(0, min(paddle2.y, HEIGHT - paddle2.height))
    #move the ball every frame
    if game_started and pygame.time.get_ticks() >= serve_time: # only move the ball if the game has started and the serve time has passed
        ball.move()
    if ball.y <= ball.radius or ball.y >= HEIGHT - ball.radius: #if the ball hits the top or bottom of the screen, reverse the y direction of the ball
        ball.dy *= -1

    # Check for wall collision

    if ball.get_rect().colliderect(paddle1.get_rect()): #if the ball collides with paddle1, reverse the x direction of the ball and increase its speed
        ball.x = paddle1.x + paddle1.width + ball.radius # set the x position of the ball to be just outside the paddle to prevent it from getting stuck inside the paddle
        
        ball.dx = abs(ball.dx) #flips the x direction of the ball to positive (to the right) if it collides with paddle1
        if abs(ball.dx) < MAX_SPEED: 
            ball.dx *= 1.08 # increase the speed of the ball in x direction by 8% 
            ball.dy *= 1.08 # increase the speed of the ball in y direction by 8%
    if ball.get_rect().colliderect(paddle2.get_rect()): #if the ball collides with paddle2, reverse the x direction of the ball and increase its speed
        ball.x = paddle2.x - ball.radius # set the x position of the ball to be just outside the paddle to prevent it from getting stuck inside the paddle
        ball.dx = -abs(ball.dx) #flips the x direction of the ball to negative (to the left) if it collides with paddle2
        if abs(ball.dx) < MAX_SPEED: 
            ball.dx *= 1.08 # increase the speed of the ball in x direction by 8% 
            ball.dy *= 1.08 # increase the speed of the ball in y direction by 8%
    # Scoring
    
    if ball.x < 0: #if the ball goes off the left side of the screen, player 2 scores a point
        player2_score += 1
        ball.reset() #reset the ball to the center of the screen
        serve_time = pygame.time.get_ticks() + 1000 #set the serve time to 1 second in the future
    elif ball.x > WIDTH: #if the ball goes off the right side of the screen, player 1 scores a point
        player1_score += 1
        ball.reset() #reset the ball to the center of the screen
        serve_time = pygame.time.get_ticks() + 1000 #set the serve time to 1 second in the future
    # Draw everything
    screen.fill(BLACK) #fill the screen with black
    paddle1.draw(screen)
    paddle2.draw(screen)
    ball.draw(screen)
    score_surface = font.render(f"Player 1: {player1_score}    Player 2: {player2_score}", True, WHITE) #render the score text on the screen
    screen.blit(score_surface, (WIDTH // 2 - score_surface.get_width() // 2, 20)) #draw the score text on the screen at the top center (blit copies the score_surface onto the screen at the specified position)

    pygame.display.flip() #update the display to show the new frame
pygame.quit() #quit pygame when the game loop ends