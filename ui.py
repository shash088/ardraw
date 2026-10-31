import cv2


class UI:

    def __init__(self):

        self.colors = [

            ("WHITE", (255, 255, 255)),
            ("CYAN", (255, 255, 0)),
            ("PINK", (255, 0, 255)),
            ("GREEN", (0, 255, 0)),
            ("YELLOW", (0, 255, 255)),
            ("RED", (0, 0, 255))

        ]

        self.selected_color = 0

        self.panel_width = 230

    def draw_panel(self, frame):

        height, width, _ = frame.shape

        x1 = width - self.panel_width
        x2 = width - 15

        overlay = frame.copy()

        cv2.rectangle(
            overlay,
            (x1, 20),
            (x2, height - 20),
            (25, 25, 35),
            -1
        )

        frame[:] = cv2.addWeighted(
            overlay,
            0.75,
            frame,
            0.25,
            0
        )

        cv2.putText(
            frame,
            "AR SKETCH",
            (x1 + 25, 60),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (255, 255, 255),
            2
        )

        # Color palette

        start_y = 100

        for i, (name, color) in enumerate(self.colors):

            x = x1 + 45 + (i % 2) * 85
            y = start_y + (i // 2) * 65

            cv2.circle(
                frame,
                (x, y),
                22,
                color,
                -1
            )

            if i == self.selected_color:

                cv2.circle(
                    frame,
                    (x, y),
                    28,
                    (255, 255, 255),
                    2
                )

        # Instructions

        cv2.putText(
            frame,
            "INDEX = DRAW",
            (x1 + 25, height - 100),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (255, 255, 255),
            1
        )

        cv2.putText(
            frame,
            "PINCH = SELECT",
            (x1 + 25, height - 70),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (255, 255, 255),
            1
        )

        return frame