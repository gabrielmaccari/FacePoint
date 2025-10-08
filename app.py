import face_recognition
import cv2
import numpy as np
import os
import subprocess


path_known = "C:\\Users\\gabri\\OneDrive\\Documentos\\Estudos\\Projetos\\Face_Point\\DataCenter\\PeopleKnow"
path_unknown = "C:\\Users\\gabri\\OneDrive\\Documentos\\Estudos\\Projetos\\Face_Point\\DataCenter\\UnknowPeople"



if os.listdir(path_unknown):
    image = face_recognition.load_image_file(f"{path_unknown}/image.jpg")
    my_face_encoding = face_recognition.face_encodings(image)[0]
    for foto in os.listdir(path_known):
        known_picture = face_recognition.load_image_file(f"{path_known}/{foto}")
        known_face_encoding = face_recognition.face_encodings(known_picture)[0]
        results = face_recognition.compare_faces([my_face_encoding], known_face_encoding)
        if results[0] == True:
            print("Ponto batido!")
        else:
            print("Não é uma foto sua!")
else:
    print("Não há fotos desconhecidas para verificar.")