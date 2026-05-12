# video_player.py
import pygame
import cv2

# Global video variables
_cap = None
_surface = None


def init_video(video_path, x, y, width, height):
    """Initialize the video player."""
    global _cap, _surface
    _cap = cv2.VideoCapture(video_path)
    _surface = None

    if not _cap.isOpened():
        raise ValueError(f"Could not open video: {video_path}")

    return _cap


def play_video():
    """Read and update the video frame."""
    global _cap, _surface

    if _cap is None:
        return False

    ret, frame = _cap.read()

    if not ret:
        # Reset to beginning
        _cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        ret, frame = _cap.read()
        if not ret:
            return False

    # Resize frame
    frame = cv2.resize(frame, (640, 360))  # Update this to your size

    # Convert BGR to RGB
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Create Pygame surface
    _surface = pygame.image.frombuffer(
        frame.tobytes(),
        (640, 360),  # Update this to your size
        'RGB'
    )

    return True


def draw_video(screen, x, y):
    """Draw the video on the screen."""
    global _surface
    if _surface:
        screen.blit(_surface, (x, y))


def stop_video():
    """Stop and release video resources."""
    global _cap
    if _cap:
        _cap.release()
        _cap = None