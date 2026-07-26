import cv2
import numpy as np

class Canvas:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.canvas = np.zeros((height, width, 3), dtype=np.uint8)
        self.color = (255, 255, 255)
        self.brush_size = 5
        self.eraser_size = 20
        self.prev_x = None
        self.prev_y = None
    def draw(self, x, y):
        if self.prev_x is None or self.prev_y is None:
            self.prev_x, self.prev_y = x, y
        cv2.line(self.canvas, (self.prev_x, self.prev_y), (x, y), self.color, self.brush_size)
        self.prev_x, self.prev_y = x, y
    def clear(self):
        self.canvas = np.zeros((self.height, self.width, 3), dtype=np.uint8)
    def erase(self, x, y):
        cv2.circle(self.canvas, (x, y), self.eraser_size, (0, 0, 0), -1)
    def change_color(self, color):
        self.color = color
    def move(self, x, y):
        if self.prev_x is None or self.prev_y is None:
            self.prev_x, self.prev_y = x, y
            return
        dx = x - self.prev_x
        dy = y - self.prev_y
        self.canvas = np.roll(self.canvas, dx, axis=1)
        self.canvas = np.roll(self.canvas, dy, axis=0)
        self.prev_x, self.prev_y = x, y