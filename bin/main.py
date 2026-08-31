import cv2
from retinaface import RetinaFace

def check_person(image_path, output_path="detected_faces.jpg"):
    faces = RetinaFace.detect_faces(image_path)

    image = cv2.imread(image_path)

    if image is None:
        return {
            "valid": False,
            "reason": "Could not load image",
            "face_count": 0
        }

    if not isinstance(faces, dict) or len(faces) == 0:
        return {
            "valid": False,
            "reason": "No face detected",
            "face_count": 0
        }

    for face_id, face in faces.items():
    
        # RetinaFace returns:
        # [x1, y1, x2, y2]
        x1, y1, x2, y2 = face["facial_area"]

        # Draw rectangle
        cv2.rectangle(
            image,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            3
        )

        # Face label
        cv2.putText(
            image,
            face_id,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        # Draw facial landmarks
        landmarks = face.get("landmarks")

        if landmarks:
            for name, point in landmarks.items():
                x, y = map(int, point)

                cv2.circle(
                    image,
                    (x, y),
                    4,
                    (255, 0, 0),
                    -1
                )

    # Save marked image
    cv2.imwrite(output_path, image)

    return {
        "valid": len(faces) == 1,
        "reason": (
            "One face detected"
            if len(faces) == 1
            else "Multiple faces detected"
        ),
        "face_count": len(faces),
        "output": output_path
    }


image_path = "/Users/jaseel/Desktop/qorfin_engin/j1.jpg"

result = check_person(
    image_path,
    "/Users/jaseel/Desktop/qorfin_engin/j1_detected.jpg"
)

print(result)