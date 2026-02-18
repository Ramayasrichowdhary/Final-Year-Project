import face_recognition

def detect_face(image1, image2):
    img1 = 'media/' + str(image1)
    img2 = 'media/' + str(image2)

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

# image1 = "nani.jpg"
# image2 = "nani_match2.jpg"
# print(detect_face(image1,image2))