"""
Classic Snake Game using Pygame
Controls: Arrow keys to move, Space to pause/restart, Escape to quit
"""

import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Game constants
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
GRID_SIZE = 20
GRID_WIDTH = WINDOW_WIDTH // GRID_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // GRID_SIZE
FPS = 10

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 200, 0)
RED = (255, 0, 0)
DARK_RED = (200, 0, 0)
GRAY = (40, 40, 40)
LIGHT_GRAY = (60, 60, 60)
BLUE = (0, 120, 255)
YELLOW = (255, 255, 0)

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)


class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        """Reset snake to initial state"""
        start_x = GRID_WIDTH // 2
        start_y = GRID_HEIGHT // 2
        self.body = [
            (start_x, start_y),
            (start_x - 1, start_y),
            (start_x - 2, start_y)
        ]
        self.direction = RIGHT
        self.grow = False

    def move(self):
        """Move the snake in the current direction"""
        head_x, head_y = self.body[0]
        dir_x, dir_y = self.direction
        new_head = (head_x + dir_x, head_y + dir_y)

        self.body.insert(0, new_head)

        if not self.grow:
            self.body.pop()
        else:
            self.grow = False

    def change_direction(self, new_direction):
        """Change direction (prevent 180-degree turns)"""
        opposite = (-self.direction[0], -self.direction[1])
        if new_direction != opposite:
            self.direction = new_direction

    def check_collision(self):
        """Check if snake collides with walls or itself"""
        head = self.body[0]

        # Wall collision
        if head[0] < 0 or head[0] >= GRID_WIDTH or head[1] < 0 or head[1] >= GRID_HEIGHT:
            return True

        # Self collision
        if head in self.body[1:]:
            return True

        return False

    def eat(self):
        """Make snake grow"""
        self.grow = True

    def get_head(self):
        """Get snake's head position"""
        return self.body[0]

    def draw(self, surface):
        """Draw the snake"""
        for i, segment in enumerate(self.body):
            x = segment[0] * GRID_SIZE
            y = segment[1] * GRID_SIZE

            if i == 0:  # Head
                color = DARK_GREEN
                # Draw eyes
                pygame.draw.rect(surface, color, (x, y, GRID_SIZE, GRID_SIZE))
                eye_size = 3
                if self.direction == RIGHT:
                    pygame.draw.circle(surface, BLACK, (x + 14, y + 6), eye_size)
                    pygame.draw.circle(surface, BLACK, (x + 14, y + 14), eye_size)
                elif self.direction == LEFT:
                    pygame.draw.circle(surface, BLACK, (x + 6, y + 6), eye_size)
                    pygame.draw.circle(surface, BLACK, (x + 6, y + 14), eye_size)
                elif self.direction == UP:
                    pygame.draw.circle(surface, BLACK, (x + 6, y + 6), eye_size)
                    pygame.draw.circle(surface, BLACK, (x + 14, y + 6), eye_size)
                else:  # DOWN
                    pygame.draw.circle(surface, BLACK, (x + 6, y + 14), eye_size)
                    pygame.draw.circle(surface, BLACK, (x + 14, y + 14), eye_size)
            else:  # Body
                # Gradient effect - darker towards tail
                shade = max(100, 255 - i * 10)
                color = (0, shade, 0)
                pygame.draw.rect(surface, color, (x, y, GRID_SIZE, GRID_SIZE))
                pygame.draw.rect(surface, DARK_GREEN, (x, y, GRID_SIZE, GRID_SIZE), 1)


class Food:
    def __init__(self):
        self.position = (0, 0)
        self.color = RED

    def spawn(self, snake_body):
        """Spawn food at a random position not occupied by snake"""
        while True:
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            if (x, y) not in snake_body:
                self.position = (x, y)
                break

    def draw(self, surface):
        """Draw the food"""
        x = self.position[0] * GRID_SIZE
        y = self.position[1] * GRID_SIZE

        # Draw apple-like food
        pygame.draw.circle(surface, RED, (x + GRID_SIZE // 2, y + GRID_SIZE // 2), GRID_SIZE // 2 - 2)
        pygame.draw.circle(surface, DARK_RED, (x + GRID_SIZE // 2, y + GRID_SIZE // 2), GRID_SIZE // 2 - 2, 2)

        # Draw stem
        pygame.draw.line(surface, (0, 100, 0), (x + GRID_SIZE // 2, y + 4), (x + GRID_SIZE // 2, y - 2), 2)

        # Draw leaf
        pygame.draw.circle(surface, (0, 150, 0), (x + GRID_SIZE // 2 + 4, y), 3)


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.big_font = pygame.font.Font(None, 72)
        self.snake = Snake()
        self.food = Food()
        self.food.spawn(self.snake.body)
        self.score = 0
        self.high_score = 0
        self.game_over = False
        self.paused = False
        self.speed = FPS

    def handle_events(self):
        """Handle keyboard and window events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False

                if self.game_over:
                    if event.key == pygame.K_SPACE:
                        self.restart()
                else:
                    if event.key == pygame.K_SPACE:
                        self.paused = not self.paused
                    elif event.key == pygame.K_UP or event.key == pygame.K_w:
                        self.snake.change_direction(UP)
                    elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                        self.snake.change_direction(DOWN)
                    elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                        self.snake.change_direction(LEFT)
                    elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        self.snake.change_direction(RIGHT)

        return True

    def update(self):
        """Update game state"""
        if not self.game_over and not self.paused:
            self.snake.move()

            # Check for food collision
            if self.snake.get_head() == self.food.position:
                self.snake.eat()
                self.score += 10
                if self.score > self.high_score:
                    self.high_score = self.score
                self.food.spawn(self.snake.body)
                # Increase speed slightly
                self.speed = min(FPS + self.score // 50, 25)

            # Check for collisions
            if self.snake.check_collision():
                self.game_over = True

    def draw_grid(self):
        """Draw background grid"""
        for x in range(0, WINDOW_WIDTH, GRID_SIZE):
            pygame.draw.line(self.screen, LIGHT_GRAY, (x, 0), (x, WINDOW_HEIGHT))
        for y in range(0, WINDOW_HEIGHT, GRID_SIZE):
            pygame.draw.line(self.screen, LIGHT_GRAY, (0, y), (WINDOW_WIDTH, y))

    def draw(self):
        """Draw all game elements"""
        self.screen.fill(BLACK)
        self.draw_grid()

        self.food.draw(self.screen)
        self.snake.draw(self.screen)

        # Draw score
        score_text = self.font.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (10, 10))

        high_score_text = self.font.render(f"High Score: {self.high_score}", True, YELLOW)
        self.screen.blit(high_score_text, (WINDOW_WIDTH - 200, 10))

        # Draw speed indicator
        speed_text = self.font.render(f"Speed: {self.speed}", True, BLUE)
        self.screen.blit(speed_text, (WINDOW_WIDTH // 2 - 50, 10))

        # Draw pause screen
        if self.paused and not self.game_over:
            pause_text = self.big_font.render("PAUSED", True, WHITE)
            pause_rect = pause_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
            pygame.draw.rect(self.screen, (0, 0, 0, 180), pause_rect.inflate(40, 20))
            self.screen.blit(pause_text, pause_rect)

            resume_text = self.font.render("Press SPACE to resume", True, WHITE)
            resume_rect = resume_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 50))
            self.screen.blit(resume_text, resume_rect)

        # Draw game over screen
        if self.game_over:
            overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT))
            overlay.set_alpha(180)
            overlay.fill(BLACK)
            self.screen.blit(overlay, (0, 0))

            game_over_text = self.big_font.render("GAME OVER", True, RED)
            game_over_rect = game_over_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 - 60))
            self.screen.blit(game_over_text, game_over_rect)

            final_score_text = self.font.render(f"Final Score: {self.score}", True, WHITE)
            final_score_rect = final_score_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2))
            self.screen.blit(final_score_text, final_score_rect)

            if self.score >= self.high_score:
                new_record_text = self.font.render("NEW HIGH SCORE!", True, YELLOW)
                new_record_rect = new_record_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 40))
                self.screen.blit(new_record_text, new_record_rect)

            restart_text = self.font.render("Press SPACE to restart", True, WHITE)
            restart_rect = restart_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 80))
            self.screen.blit(restart_text, restart_rect)

            quit_text = self.font.render("Press ESC to quit", True, WHITE)
            quit_rect = quit_text.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + 120))
            self.screen.blit(quit_text, quit_rect)

        pygame.display.flip()

    def restart(self):
        """Restart the game"""
        self.snake.reset()
        self.food.spawn(self.snake.body)
        self.score = 0
        self.game_over = False
        self.paused = False
        self.speed = FPS

    def run(self):
        """Main game loop"""
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(self.speed)

        pygame.quit()
        sys.exit()


def main():
    """Entry point"""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()