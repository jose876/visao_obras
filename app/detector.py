from ultralytics import YOLO

class DetectorPessoas:
    def __init__(self):
        self.modelo = YOLO("yolo26n.pt")

    def detectar(self, imagem):
        resultados = self.modelo.track(
            imagem,
            persist=True,
            tracker="configs/bytetrack.yaml",
            classes=[0],
            verbose=False
        )

        pessoas = []

        for resultado in resultados:
            for caixa in resultado.boxes:

                coordenadas = caixa.xyxy[0].tolist()
                confianca = float(caixa.conf[0])

                id_rastreamento = None

                if caixa.id is not None:
                    id_rastreamento = int(caixa.id[0])

                pessoas.append({
                    "coordenadas": coordenadas,
                    "confianca": confianca,
                    "id": id_rastreamento
                })

        return pessoas