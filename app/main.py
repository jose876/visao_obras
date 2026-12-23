import cv2
import csv


from app.detector import DetectorPessoas

detector = DetectorPessoas()
pessoas_detectadas = set()


with open("deteccoes.csv", "w",) as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["id", "coordenadas", "confianca"])

video = cv2.VideoCapture("videos/teste.mp4")

if not video.isOpened():
    print("Não foi possível abrir o vídeo.")
    exit()

print("Vídeo aberto com sucesso!")
largura = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
altura = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))

print("Resolução do vídeo:", largura, "x", altura)


cv2.namedWindow("Detector de Pessoas", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Detector de Pessoas", 960, 540)


while True:
    sucesso, frame = video.read()

    if not sucesso:
        print("Fim do video.")
        break

    
    
    pessoas = detector.detectar(frame)

    for pessoa in pessoas:
        
    
        x1, y1, x2, y2 = map(int, pessoa["coordenadas"])
        pessoas_detectadas.add(pessoa["id"])
        
        print("ID detectado:", pessoa["id"])
        
        centro_x = (x1 + x2) // 2
        centro_y = (y1 + y2) // 2
        
       
        
        cv2.circle(
            frame, (centro_x, centro_y),
            5,
            (0, 0, 255),
            -1
        )

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

        cv2.putText(
            frame,
            f"ID: {pessoa['id']}",
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )
    cv2.putText(
    frame,
    f"Pessoas detectadas: {len(pessoas_detectadas)}",
    (30, 50),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (0, 255, 0),
    2
    )
    
    
    cv2.imshow("Detector de Pessoas", frame)
    
    tecla = cv2.waitKey(1) & 0xFF
    
    
    if cv2.getWindowProperty(
        "Detector de Pessoas",
        cv2.WND_PROP_VISIBLE
    ) < 1:
        break

    if tecla == ord("q"):
        break

print("IDs de pessoas detectadas:", len(pessoas_detectadas))
video.release()
cv2.destroyAllWindows()