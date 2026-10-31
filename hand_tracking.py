import cv2
import mediapipe as mp
import math


class HandTracker:

    def __init__(self):

        self.mp_hands = mp.solutions.hands

        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.6,
            min_tracking_confidence=0.6
        )

        self.drawer = mp.solutions.drawing_utils

    def process(self, frame):

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        results = self.hands.process(rgb)

        return results

    def draw_landmarks(self, frame, results):

        if results.multi_hand_landmarks:

            for hand in results.multi_hand_landmarks:

                self.drawer.draw_landmarks(
                    frame,
                    hand,
                    self.mp_hands.HAND_CONNECTIONS
                )

    def get_index_tip(self, hand):

        point = hand.landmark[8]

        return point.x, point.y

    def is_index_extended(self, hand):

        index_tip = hand.landmark[8]
        index_pip = hand.landmark[6]

        return index_tip.y < index_pip.y

    def is_open_palm(self, hand):

        index = hand.landmark[8]
        middle = hand.landmark[12]
        ring = hand.landmark[16]
        pinky = hand.landmark[20]

        index_pip = hand.landmark[6]
        middle_pip = hand.landmark[10]
        ring_pip = hand.landmark[14]
        pinky_pip = hand.landmark[18]

        return (
            index.y < index_pip.y
            and middle.y < middle_pip.y
            and ring.y < ring_pip.y
            and pinky.y < pinky_pip.y
        )

    def is_pinching(self, hand):

        thumb = hand.landmark[4]
        index = hand.landmark[8]

        distance = math.sqrt(
            (thumb.x - index.x) ** 2
            + (thumb.y - index.y) ** 2
        )

        return distance < 0.055