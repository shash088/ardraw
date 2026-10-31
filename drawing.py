import cv2
import numpy as np


class DrawingBoard:

    def __init__(self, width, height):

        self.width = width
        self.height = height

        self.layer = np.zeros(
            (height, width, 4),
            dtype=np.uint8
        )

        self.points = []

        self.color = (255, 255, 255, 255)

        self.brush_size = 6

        self.eraser = False

    def set_color(self, color):

        self.color = color

        self.eraser = False

    def set_brush_size(self, size):

        self.brush_size = size

    def set_eraser(self, enabled):

        self.eraser = enabled

    def start_stroke(self, x, y):

        self.points = [(x, y)]

    def add_point(self, x, y):

        if not self.points:

            self.points = [(x, y)]

            return

        previous = self.points[-1]

        if self.eraser:

            color = (0, 0, 0, 0)

        else:

            color = self.color

        cv2.line(
            self.layer,
            previous,
            (x, y),
            color,
            self.brush_size,
            cv2.LINE_AA
        )

        self.points.append((x, y))

    def end_stroke(self):

        self.points = []

    def clear(self):

        self.layer[:] = 0

    def get_layer(self):

        return self.layer

    def save(self, filename):

        bgr = cv2.cvtColor(
            self.layer,
            cv2.COLOR_BGRA2BGR
        )

        cv2.imwrite(
            filename,
            bgr
        )