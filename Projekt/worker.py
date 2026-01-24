import os
import cv2
import requests
import uuid
from celery import Celery
from ultralytics import YOLO

# Konfiguracja Celery - broker to nasz RabbitMQ
celery_app = Celery(
    'worker',
    broker='amqp://guest:guest@localhost:5672//',
    backend='rpc://'  # Używamy RPC do przechowywania wyników
)

# Ładowanie modelu (YOLOv8 nano - szybki i lekki)
model = YOLO("yolov8n.pt")

# Upewnij się, że foldery istnieją
os.makedirs("images", exist_ok=True)
os.makedirs("processed", exist_ok=True)


def detect_people(image_path, task_id):
    """Główna logika detekcji: czyta obraz, liczi ludzi, rysuje ramki."""
    # Wczytaj obraz
    img = cv2.imread(image_path)
    if img is None:
        return {"error": "Nie można otworzyć pliku"}

    # Detekcja (klasa 0 to 'person' w COCO dataset)
    results = model(img, classes=[0], verbose=False)

    count = 0
    # Rysowanie ramek
    for r in results:
        boxes = r.boxes
        count = len(boxes)
        # Narysuj ramki na oryginalnym obrazie
        for box in boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(img, "Person", (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    # Zapisz przetworzony plik
    output_filename = f"processed/{task_id}.jpg"
    cv2.imwrite(output_filename, img)

    return {
        "count": count,
        "processed_image": output_filename,
        "original_image": image_path
    }


@celery_app.task(bind=True, name="process_image")
def process_image_task(self, input_data):
    """Zadanie w kolejce. input_data to słownik z typem i źródłem."""
    task_id = self.request.id
    source_type = input_data.get("type")
    source = input_data.get("source")

    local_path = ""

    try:
        if source_type == "url":
            # Pobierz z internetu
            response = requests.get(source, stream=True)
            if response.status_code == 200:
                local_path = f"images/{task_id}.jpg"
                with open(local_path, 'wb') as f:
                    for chunk in response.iter_content(1024):
                        f.write(chunk)
            else:
                return {"error": "Nie udało się pobrać pliku z URL"}

        elif source_type == "local_path":
            # Plik już jest na dysku (np. z uploadu lub wskazania ścieżki)
            local_path = source

        # Wykonaj detekcję
        result = detect_people(local_path, task_id)
        return result

    except Exception as e:
        return {"error": str(e)}