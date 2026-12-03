import pygame
import random

# Initialize pygame
pygame.init()

# Window settings
WIDTH = 900
HEIGHT = 650

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Moodify - Digital Art Generator")

# Mood colors
moods = {
    "Happy": ["#FFD166", "#FF9F68", "#F76C8A", "#FFF0A5"],
    "Sad": ["#7895CB", "#A0BFE0", "#B9D7EA", "#DDE6ED"],
    "Calm": ["#A8D5BA", "#C1E1C1", "#E2F0CB", "#B5CDA5"],
    "Excited": ["#FF595E", "#FFCA3A", "#FF924C", "#C77DFF"]
}

current_mood = "Happy"
shapes = []

# Create artwork
def create_art(mood):
    global shapes
    shapes = []

    for i in range(55):
        x = random.randint(40, WIDTH - 40)
        y = random.randint(150, HEIGHT - 40)
        size = random.randint(15, 65)

        color = random.choice(moods[mood])
        shape = random.choice(["circle", "square"])

        shapes.append((x, y, size, color, shape))

# Draw artwork
def draw_art():
    screen.fill(moods[current_mood][0])

    for x, y, size, color, shape in shapes:
        if shape == "circle":
            pygame.draw.circle(screen, color, (x, y), size)
        else:
            pygame.draw.rect(screen, color, (x, y, size, size))


# Save artwork
def save_artwork():
    pygame.image.save(screen, "my_moodify_artwork.png")
    print("Artwork saved!")

# Start artwork
create_art(current_mood)

# Main loop
running = True

while running:
    draw_art()
    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                create_art(current_mood)

            elif event.button == 3:
                save_artwork()

pygame.quit()