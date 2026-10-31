import cv2
import os
import time

from hand_tracking import HandTracker
from drawing import DrawingBoard
from ui import UI


# ==========================================
# CAMERA
# ==========================================

camera = cv2.VideoCapture(0)

if not camera.isOpened():

    print("ERROR: Camera could not be opened.")

    input("Press Enter to exit...")

    exit()


# ==========================================
# CAMERA SIZE
# ==========================================

camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)


# ==========================================
# OBJECTS
# ==========================================

tracker = HandTracker()

ui = UI()

drawing = DrawingBoard(
    1280,
    720
)


# ==========================================
# STATE
# ==========================================

drawing_active = False

last_pinch = False

save_folder = "drawings"

os.makedirs(
    save_folder,
    exist_ok=True
)


print()
print("==============================")
print("        AR SKETCH")
print("==============================")
print()
print("INDEX FINGER  = DRAW")
print("OPEN HAND     = STOP")
print("PINCH         = SELECT")
print("C             = CLEAR")
print("S             = SAVE")
print("E             = ERASER")
print("Q             = QUIT")
print()


# ==========================================
# MAIN LOOP
# ==========================================

while True:

    success, frame = camera.read()

    if not success:

        print("Camera frame error.")

        break


    # Mirror camera

    frame = cv2.flip(
        frame,
        1
    )


    height, width, _ = frame.shape


    # Resize drawing layer if camera differs

    if (
        drawing.width != width
        or drawing.height != height
    ):

        drawing = DrawingBoard(
            width,
            height
        )


    # ======================================
    # HAND TRACKING
    # ======================================

    results = tracker.process(frame)


    drawing_now = False


    if results.multi_hand_landmarks:

        hand = results.multi_hand_landmarks[0]

        x_normal, y_normal = tracker.get_index_tip(
            hand
        )

        x = int(
            x_normal * width
        )

        y = int(
            y_normal * height
        )


        index_up = tracker.is_index_extended(
            hand
        )

        open_palm = tracker.is_open_palm(
            hand
        )

        pinch = tracker.is_pinching(
            hand
        )


        # ==================================
        # DRAWING
        # ==================================

        if index_up and not open_palm and not pinch:

            drawing_now = True

            if not drawing_active:

                drawing.start_stroke(
                    x,
                    y
                )

                drawing_active = True

            else:

                drawing.add_point(
                    x,
                    y
                )

        else:

            if drawing_active:

                drawing.end_stroke()

                drawing_active = False


        # ==================================
        # PINCH
        # ==================================

        if pinch and not last_pinch:

            # Cycle through colors

            ui.selected_color += 1

            if ui.selected_color >= len(
                ui.colors
            ):

                ui.selected_color = 0


            name, color = ui.colors[
                ui.selected_color
            ]


            drawing.set_color(
                (
                    color[0],
                    color[1],
                    color[2],
                    255
                )
            )


        last_pinch = pinch


        # ==================================
        # FINGER CURSOR
        # ==================================

        cv2.circle(
            frame,
            (x, y),
            10,
            (0, 255, 255),
            -1
        )


    else:

        if drawing_active:

            drawing.end_stroke()

            drawing_active = False

        last_pinch = False


    # ======================================
    # COMBINE DRAWING WITH CAMERA
    # ======================================

    layer = drawing.get_layer()


    bgr_layer = layer[:, :, :3]

    alpha = layer[:, :, 3] / 255.0

    alpha = alpha[:, :, None]


    frame = (
        frame * (1 - alpha)
        + bgr_layer * alpha
    ).astype("uint8")


    # ======================================
    # UI
    # ======================================

    frame = ui.draw_panel(
        frame
    )


    # ======================================
    # STATUS
    # ======================================

    if drawing_now:

        status = "DRAWING"

    else:

        status = "READY"


    cv2.putText(
        frame,
        status,
        (30, height - 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2
    )


    # ======================================
    # SHOW
    # ======================================

    cv2.imshow(
        "AR Sketch",
        frame
    )


    # ======================================
    # KEYBOARD
    # ======================================

    key = cv2.waitKey(1) & 0xFF


    if key == ord("q"):

        break


    if key == ord("c"):

        drawing.clear()


    if key == ord("e"):

        drawing.set_eraser(
            not drawing.eraser
        )


    if key == ord("s"):

        filename = os.path.join(
            save_folder,
            f"drawing_{int(time.time())}.png"
        )

        drawing.save(
            filename
        )

        print(
            "Saved:",
            filename
        )


# ==========================================
# CLEANUP
# ==========================================

camera.release()

cv2.destroyAllWindows()