import cv2

from app.detector import DetectorPessoas

detector = DetectorPessoas()

video = cv2.VideoCapture("videos/teste.mp4")

if not video.isOpened():
    print("Não foi possível abrir o vídeo.")
    exit()

print("Vídeo aberto com sucesso!")


cv2.namedWindow("Detector de Pessoas", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Detector de Pessoas", 960, 540)

while True:
    sucesso, frame = video.read()

    if not sucesso:
        print("Não foi possível ler o frame do vídeo.")
        break

    pessoas = detector.detectar(frame)

    for pessoa in pessoas:
        x1, y1, x2, y2 = map(int, pessoa["coordenadas"])
        id_pessoa = pessoa["id"]
        
        
        centro_x = (x1 + x2) // 2
        centro_y = (y1 + y2) // 2
        
        
        cv2.circle(
            frame, (centro_x, centro_y),
            50,
            (0, 0, 255),
            -1
        )

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

        cv2.putText(
            frame,
            f"ID: {id_pessoa}",
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

    cv2.imshow("Detector de Pessoas", frame)

    if cv2.waitKey(25) & 0xFF == ord("q"):
        break
    
    
video.release()
cv2.destroyAllWindows()