import pygame
import random
import sys
import math
from pygame import gfxdraw

# Initialize Pygame
pygame.init()
pygame.mixer.init()

# Constants
WIDTH = 900
HEIGHT = 700
BLOCK_SIZE = 25
FPS = 15
GRID_WIDTH = WIDTH - 200  # Space for UI on the right

# Colors
BACKGROUND = (15, 20, 30)
GRID_COLOR = (30, 35, 45)
SNAKE_HEAD = (46, 204, 113)
SNAKE_BODY = (39, 174, 96)
FOOD_COLOR = (231, 76, 60)
UI_BG = (25, 30, 40)
UI_TEXT = (236, 240, 241)
UI_ACCENT = (52, 152, 219)
PARTICLE_COLORS = [(241, 196, 15), (230, 126, 34), (155, 89, 182)]

# Particle class for visual effects
class Particle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.size = random.randint(3, 8)
        self.speed_x = random.uniform(-2, 2)
        self.speed_y = random.uniform(-2, 2)
        self.life = random.randint(20, 40)
        self.gravity = 0.1
    
    def update(self):
        self.x += self.speed_x
        self.y += self.speed_y
        self.speed_y += self.gravity
        self.life -= 1
        self.size = max(0, self.size - 0.1)
        return self.life > 0
    
    def draw(self, screen):
        if self.size > 0:
            pygame.gfxdraw.filled_circle(screen, int(self.x), int(self.y), int(self.size), self.color)
            pygame.gfxdraw.aacircle(screen, int(self.x), int(self.y), int(self.size), self.color)

class Snake:
    def __init__(self):
        self.positions = [(GRID_WIDTH // 2, HEIGHT // 2)]
        self.direction = (BLOCK_SIZE, 0)  # Start moving right
        self.grow = False
        self.particles = []
        self.speed = FPS
        self.last_move_time = 0
    
    def move(self, current_time):
        # Smooth movement based on time
        if current_time - self.last_move_time < 1000 / self.speed:
            return True
        
        self.last_move_time = current_time
        head_x, head_y = self.positions[0]
        new_head = (head_x + self.direction[0], head_y + self.direction[1])
        
        # Wrap around screen
        if new_head[0] < 0:
            new_head = (GRID_WIDTH - BLOCK_SIZE, new_head[1])
        elif new_head[0] >= GRID_WIDTH:
            new_head = (0, new_head[1])
        if new_head[1] < 0:
            new_head = (new_head[0], HEIGHT - BLOCK_SIZE)
        elif new_head[1] >= HEIGHT:
            new_head = (new_head[0], 0)
        
        # Check self collision
        if new_head in self.positions:
            return False
        
        # Create movement particles
        for _ in range(3):
            px = head_x + BLOCK_SIZE // 2 + random.randint(-5, 5)
            py = head_y + BLOCK_SIZE // 2 + random.randint(-5, 5)
            self.particles.append(Particle(px, py, random.choice(PARTICLE_COLORS)))
        
        self.positions.insert(0, new_head)
        
        if not self.grow:
            self.positions.pop()
        else:
            self.grow = False
        
        return True
    
    def change_direction(self, direction):
        # Prevent moving in opposite direction
        if ((self.direction[0] * -1, self.direction[1] * -1) != direction):
            self.direction = direction
    
    def grow_snake(self):
        self.grow = True
        # Increase speed slightly with each food
        self.speed = min(FPS + 2, self.speed + 0.2)
    
    def update_particles(self):
        self.particles = [p for p in self.particles if p.update()]
    
    def draw(self, screen):
        # Draw snake with gradient and rounded corners
        for i, pos in enumerate(self.positions):
            x, y = pos
            color = SNAKE_HEAD if i == 0 else SNAKE_BODY
            
            # Create gradient effect
            if i > 0:
                fade = max(0.7, 1.0 - (i * 0.02))
                color = tuple(int(c * fade) for c in color)
            
            # Draw rounded rectangle for snake segments
            rect = pygame.Rect(x + 2, y + 2, BLOCK_SIZE - 4, BLOCK_SIZE - 4)
            pygame.draw.rect(screen, color, rect, border_radius=6)
            
            # Draw highlight on head
            if i == 0:
                highlight = pygame.Rect(x + 4, y + 4, BLOCK_SIZE - 8, BLOCK_SIZE - 8)
                pygame.draw.rect(screen, (255, 255, 255, 100), highlight, border_radius=4, width=2)
        
        # Draw particles
        for particle in self.particles:
            particle.draw(screen)

class Food:
    def __init__(self):
        self.position = self.generate_position()
        self.animation_offset = 0
        self.pulse_speed = 0.05
        self.glow_particles = []
    
    def generate_position(self):
        x = random.randint(0, (GRID_WIDTH - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
        y = random.randint(0, (HEIGHT - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
        return (x, y)
    
    def respawn(self, snake_positions):
        while True:
            self.position = self.generate_position()
            if self.position not in snake_positions:
                break
        # Create explosion particles at old position
        for _ in range(15):
            px = self.position[0] + BLOCK_SIZE // 2 + random.randint(-10, 10)
            py = self.position[1] + BLOCK_SIZE // 2 + random.randint(-10, 10)
            self.glow_particles.append(Particle(px, py, FOOD_COLOR))
    
    def update(self):
        self.animation_offset += self.pulse_speed
        self.glow_particles = [p for p in self.glow_particles if p.update()]
    
    def draw(self, screen):
        x, y = self.position
        
        # Draw pulsing glow effect
        pulse = math.sin(self.animation_offset) * 3 + 8
        for i in range(3):
            glow_size = int(BLOCK_SIZE + pulse + i * 3)  # Convert to int
            glow_rect = pygame.Rect(
                x - (glow_size - BLOCK_SIZE) // 2,
                y - (glow_size - BLOCK_SIZE) // 2,
                glow_size,
                glow_size
            )
            alpha = 50 - i * 15
            glow_surface = pygame.Surface((glow_size, glow_size), pygame.SRCALPHA)
            pygame.draw.rect(glow_surface, (*FOOD_COLOR, alpha), glow_surface.get_rect(), border_radius=glow_size//2)
            screen.blit(glow_surface, glow_rect)
        
        # Draw food with shine effect
        food_rect = pygame.Rect(x + 3, y + 3, BLOCK_SIZE - 6, BLOCK_SIZE - 6)
        pygame.draw.rect(screen, FOOD_COLOR, food_rect, border_radius=8)
        
        # Draw shine
        shine_rect = pygame.Rect(x + 5, y + 5, BLOCK_SIZE // 3, BLOCK_SIZE // 3)
        pygame.draw.rect(screen, (255, 255, 255, 150), shine_rect, border_radius=3)
        
        # Draw glow particles
        for particle in self.glow_particles:
            particle.draw(screen)

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Snake Game - Enhanced Edition")
        self.clock = pygame.time.Clock()
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 32)
        self.font_small = pygame.font.Font(None, 24)
        self.reset_game()
        
        # Load sounds if available
        try:
            self.eat_sound = pygame.mixer.Sound(pygame.mixer.Sound(buffer=bytes([0])))  # Placeholder
            self.game_over_sound = pygame.mixer.Sound(pygame.mixer.Sound(buffer=bytes([0])))
        except:
            self.eat_sound = None
            self.game_over_sound = None
    
    def reset_game(self):
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.high_score = self.load_high_score()
        self.game_over = False
        self.start_time = pygame.time.get_ticks()
        self.paused = False
    
    def load_high_score(self):
        try:
            with open("highscore.txt", "r") as f:
                return int(f.read())
        except:
            return 0
    
    def save_high_score(self):
        if self.score > self.high_score:
            self.high_score = self.score
            try:
                with open("highscore.txt", "w") as f:
                    f.write(str(self.high_score))
            except:
                pass
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False
                
                if self.game_over:
                    if event.key == pygame.K_r:
                        self.reset_game()
                    elif event.key == pygame.K_q:
                        return False
                elif event.key == pygame.K_p:
                    self.paused = not self.paused
                elif not self.paused:
                    if event.key == pygame.K_UP or event.key == pygame.K_w:
                        self.snake.change_direction((0, -BLOCK_SIZE))
                    elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                        self.snake.change_direction((0, BLOCK_SIZE))
                    elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                        self.snake.change_direction((-BLOCK_SIZE, 0))
                    elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        self.snake.change_direction((BLOCK_SIZE, 0))
        
        return True
    
    def update(self):
        if self.paused or self.game_over:
            return
        
        current_time = pygame.time.get_ticks()
        
        # Update animations
        self.food.update()
        self.snake.update_particles()
        
        # Move snake
        if not self.snake.move(current_time):
            self.game_over = True
            self.save_high_score()
            if self.game_over_sound:
                self.game_over_sound.play()
        
        # Check food collision
        if self.snake.positions[0] == self.food.position:
            self.snake.grow_snake()
            self.food.respawn(self.snake.positions)
            self.score += 10
            if self.eat_sound:
                self.eat_sound.play()
    
    def draw_grid(self):
        # Draw subtle grid
        for x in range(0, GRID_WIDTH, BLOCK_SIZE):
            pygame.draw.line(self.screen, GRID_COLOR, (x, 0), (x, HEIGHT), 1)
        for y in range(0, HEIGHT, BLOCK_SIZE):
            pygame.draw.line(self.screen, GRID_COLOR, (0, y), (GRID_WIDTH, y), 1)
    
    def draw_ui(self):
        # Draw UI background
        ui_rect = pygame.Rect(GRID_WIDTH, 0, WIDTH - GRID_WIDTH, HEIGHT)
        pygame.draw.rect(self.screen, UI_BG, ui_rect)
        
        # Draw UI border
        pygame.draw.line(self.screen, UI_ACCENT, (GRID_WIDTH, 0), (GRID_WIDTH, HEIGHT), 3)
        
        # UI content
        y_offset = 40
        
        # Title
        title = self.font_large.render("SNAKE", True, UI_ACCENT)
        self.screen.blit(title, (GRID_WIDTH + 20, y_offset))
        y_offset += 70
        
        # Score
        score_text = self.font_medium.render(f"SCORE: {self.score}", True, UI_TEXT)
        self.screen.blit(score_text, (GRID_WIDTH + 20, y_offset))
        y_offset += 50
        
        # High Score
        high_score_text = self.font_small.render(f"HIGH SCORE: {self.high_score}", True, UI_TEXT)
        self.screen.blit(high_score_text, (GRID_WIDTH + 20, y_offset))
        y_offset += 40
        
        # Length
        length_text = self.font_small.render(f"LENGTH: {len(self.snake.positions)}", True, UI_TEXT)
        self.screen.blit(length_text, (GRID_WIDTH + 20, y_offset))
        y_offset += 40
        
        # Speed
        speed_text = self.font_small.render(f"SPEED: {self.snake.speed:.1f}", True, UI_TEXT)
        self.screen.blit(speed_text, (GRID_WIDTH + 20, y_offset))
        y_offset += 60
        
        # Controls
        controls = [
            "CONTROLS:",
            "WASD or Arrow Keys - Move",
            "P - Pause",
            "R - Restart",
            "Q / ESC - Quit"
        ]
        
        for i, text in enumerate(controls):
            control_text = self.font_small.render(text, True, UI_TEXT if i > 0 else UI_ACCENT)
            self.screen.blit(control_text, (GRID_WIDTH + 20, y_offset))
            y_offset += 30
        
        y_offset += 30
        
        # Game state
        if self.paused:
            state_text = self.font_medium.render("PAUSED", True, (241, 196, 15))
            self.screen.blit(state_text, (GRID_WIDTH + 20, y_offset))
        elif self.game_over:
            state_text = self.font_medium.render("GAME OVER", True, (231, 76, 60))
            self.screen.blit(state_text, (GRID_WIDTH + 20, y_offset))
    
    def draw(self):
        # Draw background
        self.screen.fill(BACKGROUND)
        
        # Draw grid
        self.draw_grid()
        
        if not self.game_over and not self.paused:
            # Draw game elements
            self.snake.draw(self.screen)
            self.food.draw(self.screen)
        
        # Draw UI
        self.draw_ui()
        
        # Draw game over screen
        if self.game_over:
            # Semi-transparent overlay
            overlay = pygame.Surface((GRID_WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            self.screen.blit(overlay, (0, 0))
            
            # Game over text
            game_over_text = self.font_large.render("GAME OVER", True, (231, 76, 60))
            score_text = self.font_medium.render(f"Final Score: {self.score}", True, UI_TEXT)
            restart_text = self.font_small.render("Press R to restart or Q to quit", True, UI_TEXT)
            
            game_over_rect = game_over_text.get_rect(center=(GRID_WIDTH//2, HEIGHT//2 - 50))
            score_rect = score_text.get_rect(center=(GRID_WIDTH//2, HEIGHT//2))
            restart_rect = restart_text.get_rect(center=(GRID_WIDTH//2, HEIGHT//2 + 50))
            
            self.screen.blit(game_over_text, game_over_rect)
            self.screen.blit(score_text, score_rect)
            self.screen.blit(restart_text, restart_rect)
        
        # Draw pause screen
        elif self.paused:
            overlay = pygame.Surface((GRID_WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 150))
            self.screen.blit(overlay, (0, 0))
            
            pause_text = self.font_large.render("PAUSED", True, (241, 196, 15))
            continue_text = self.font_small.render("Press P to continue", True, UI_TEXT)
            
            pause_rect = pause_text.get_rect(center=(GRID_WIDTH//2, HEIGHT//2 - 20))
            continue_rect = continue_text.get_rect(center=(GRID_WIDTH//2, HEIGHT//2 + 30))
            
            self.screen.blit(pause_text, pause_rect)
            self.screen.blit(continue_text, continue_rect)
        
        pygame.display.flip()
    
    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)  # Fixed 60 FPS for smooth animations
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = Game()
    game.run()