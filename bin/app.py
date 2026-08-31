import cv2
from pathlib import Path


def contains_faces(image_path):
    # Load the pre-trained Haar Cascade classifier for face detection
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )

    # Read the image
    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(f"Could not open or find the image: {image_path}")

    # Convert image to grayscale (required for Haar Cascade)
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Detect faces in the image
    faces = face_cascade.detectMultiScale(
        gray_image,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    print(f"Number of faces detected: {len(faces)}")

    # Returns True if at least one face is detected, otherwise False
    return len(faces) > 0


def save_processed_images(image_path):
    image_path = Path(image_path)
    image = cv2.imread(str(image_path))

    if image is None:
        raise FileNotFoundError(f"Could not open or find the image: {image_path}")

    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray_output_path = image_path.with_name(f"{image_path.stem}_gray{image_path.suffix}")
    cv2.imwrite(str(gray_output_path), gray_image)

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )
    faces = face_cascade.detectMultiScale(
        gray_image,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    marked_image = image.copy()
    for x, y, w, h in faces:
        cv2.rectangle(marked_image, (x, y), (x + w, y + h), (0, 255, 0), 2)

    marked_output_path = image_path.with_name(f"{image_path.stem}_faces{image_path.suffix}")
    cv2.imwrite(str(marked_output_path), marked_image)

    print(f"Gray image saved to: {gray_output_path}")
    print(f"Face-marked image saved to: {marked_output_path}")
    return len(faces), gray_output_path, marked_output_path


# Usage example
image_path = "/Users/jaseel/Desktop/qorfin_engin/j2.JPG"

face_count, gray_path, marked_path = save_processed_images(image_path)

if face_count > 0:
    print("Face detected!")
else:
    print("No faces found.")

print(f"Saved grayscale image: {gray_path}")
print(f"Saved face-marked image: {marked_path}")