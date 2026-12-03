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
    "happy": ["#FFD166", "#FF9F68", "#F76C8A", "#FFF0A5"],
    "sad": ["#7895CB", "#A0BFE0", "#B9D7EA", "#DDE6ED"],
    "calm": ["#A8D5BA", "#C1E1C1", "#E2F0CB", "#B5CDA5"],
    "excited": ["#FF595E", "#FFCA3A", "#FF924C", "#C77DFF"]
}

# Ask user for their mood
current_mood = input("How are you feeling? (Happy, Sad, Calm, Excited): ").lower()

# Check mood
if current_mood not in moods:
    current_mood = "happy"

shapes = []

# Create artwork
def create_art():
    global shapes
    shapes = []

    for i in range(55):
        x = random.randint(40, WIDTH - 40)
        y = random.randint(40, HEIGHT - 40)
        size = random.randint(15, 65)

        color = random.choice(moods[current_mood])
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


# Generate first artwork
create_art()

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
                create_art()

            elif event.button == 3:
                save_artwork()

pygame.quit()