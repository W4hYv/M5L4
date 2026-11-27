import cv2


def process_image(image_path, output_path):
    # Memuat pengklasifikasi yang telah dilatih untuk mendeteksi wajah
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

    # Memuat gambar
    image = 

    # Mengubah gambar menjadi abu-abu untuk meningkatkan kinerja detektor
    gray = 

    # Mendeteksi wajah dalam gambar
    faces = 

    # Mengaburkan area di sekitar setiap wajah yang terdeteksi
    for (x, y, w, h) in faces:
        # Mengekstrak area wajah
        face_region = image[y:y+h, x:x+w]

        # Menerapkan pengaburan
        blurred_face = 

        # Mengganti area wajah dengan gambar yang dikaburkan
        image[y:y+h, x:x+w] = blurred_face

    # Menyimpan gambar yang telah diproses
    


# Menguji kode
process_image("face.png", "output.png")