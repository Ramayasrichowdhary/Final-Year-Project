import os
import face_recognition

def detect_face(image1, image2):
    # Validate that both images are provided
    if not image1 or not image2:
        return [False]

    img1 = 'media/' + str(image1)
    img2 = 'media/' + str(image2)

    # Check if image files exist on disk
    if not os.path.isfile(img1) or not os.path.isfile(img2):
        return [False]

    try:
        known_image = face_recognition.load_image_file(img1)
        unknown_image = face_recognition.load_image_file(img2)

        known_encodings = face_recognition.face_encodings(known_image)
        unknown_encodings = face_recognition.face_encodings(unknown_image)

        if len(known_encodings) == 0 or len(unknown_encodings) == 0:
            # No face found in one of the images
            return [False]

        known_encoding = known_encodings[0]
        unknown_encoding = unknown_encodings[0]

        results = face_recognition.compare_faces([known_encoding], unknown_encoding)
        return results
    except Exception as e:
        print(f'Error during face detection: {e}')
        return [False]

# image1 = "nani.jpg"
# image2 = "nani_match2.jpg"
# print(detect_face(image1,image2))