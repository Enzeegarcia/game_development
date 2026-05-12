import pygame
import cv2
import constant


pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()

# Load video
cap = cv2.VideoCapture('your_video.mp4')

running = True
while running:
    ret, frame = cap.read()
    if not ret:
        break

    # 2. Resize frame to match your specific width and height
    # cv2.resize expects (width, height)
    frame = cv2.resize(frame, (SCREEN_WIDTH, SCREEN_HEIGHT))

    # 3. Convert BGR to RGB
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # 4. Create Pygame surface using your specific width and height
    # frombuffer expects (width, height)
    frame_surface = pygame.image.frombuffer(
        frame.tobytes(),
        (SCREEN_WIDTH, SCREEN_HEIGHT),  # Use your variables here
        'RGB'
    )

    # 5. Display
    screen.blit(frame_surface, (0, 0))
    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    clock.tick(30)

cap.release()
pygame.quit()