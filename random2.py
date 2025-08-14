# this is on branch 2 for patelington


# Make sure to install pyfiglet first:
# conda install -c conda-forge pyfiglet
import pyfiglet
import random

# List of some fun fonts you can experiment with
fonts = [
    "slant", "block", "banner3-D", "doom", "isometric1",
    "larry3d", "speed", "starwars", "big", "epic"
]

# Pick a random font each time you run
font_choice = random.choice(fonts)

# Create the ASCII art
ascii_banner = pyfiglet.figlet_format("Shreshth Rajan", font=font_choice)

# Print with some color effects (optional, using ANSI escape codes)
# Example: Yellow text on black background
print("\033[1;33;40m" + ascii_banner + "\033[0m")