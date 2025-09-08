import numpy as np
import cv2 as cv
from random import randint


def map_characters(point, max, character_length):
    return int(point / max * character_length - 1)


def ascii_convert(
    frame,
    scale_factor=0.1,
    characters="        .:░▒▓█",
    inverse=True,
    char_height=8,
    char_width=12,
    font_size=0.4,
):
    height, width = frame.shape[:2]
    inverse_value = 1 if inverse else -1
    new_frame = np.zeros((height, width), np.uint8)

    # convert to gray scale
    frame = cv.resize(
        frame,
        (width // char_width, height // char_height),
        interpolation=cv.INTER_NEAREST,
    )
    frame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)

    for col in range(frame.shape[0]):
        for row in range(frame.shape[1]):
            # map the char index values to brightness values
            char_index = map_characters(frame[col, row], 255, len(characters))
            ascii_char = characters[char_index * inverse_value]

            # show ascii values
            cv.putText(
                new_frame,
                ascii_char,
                org=(row * char_width + 12, col * char_height + 5),
                fontFace=cv.FONT_HERSHEY_SIMPLEX,
                fontScale=font_size,
                color=(255, 255, 255),
                thickness=1,
            )

    return new_frame


source = 0
cap = cv.VideoCapture(source)

# make function to make setting the resolution quicker/easier
cap.set(cv.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv.CAP_PROP_FRAME_HEIGHT, 720)

if not cap.isOpened():
    print("Cannot open camera")
    exit()
while True:
    # Capture frame-by-frame
    ret, frame = cap.read()

    # if frame is read correctly ret is True
    if not ret:
        print("Can't receive frame (stream end?). Exiting ...")
        break

    # Our operations on the frame come here

    # flip camera footage
    if isinstance(source, int):
        frame = cv.flip(frame, 1)

    character_densities = [
        "Ñ@#W$9876543210?!abc;:+=-,._          ",
        "       .:-i|=+%O#@",
    ]
    frame = ascii_convert(
        frame,
        characters=character_densities[1],
        inverse=True,
        char_height=12,
        char_width=8,
    )

    # Display the resulting frame
    cv.imshow("frame", frame)
    if cv.waitKey(1) == ord("q"):
        break

# When everything done, release the capture
cap.release()
cv.destroyAllWindows()
