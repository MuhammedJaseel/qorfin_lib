from deepface import DeepFace

def compare_persons(image1_path, image2_path):
    try:
        result = DeepFace.verify(
            img1_path=image1_path,
            img2_path=image2_path,
            model_name="ArcFace",
            detector_backend="retinaface",
            enforce_detection=True
        )

        return {
            "same_person": result["verified"],
            "distance": result["distance"],
            "threshold": result["threshold"],
            "model": result["model"],
            "detector": result["detector_backend"]
        }

    except Exception as e:
        return {
            "same_person": False,
            "error": str(e)
        }


image1 = "/Users/jaseel/Desktop/qorfin_engin/s1.jpg"
image2 = "/Users/jaseel/Desktop/qorfin_engin/j2.jpg"

result = compare_persons(image1, image2)

print(result)