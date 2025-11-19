from ultralytics import YOLO
import cv2

class AkilliGoz:
    def __init__(self):
        print("👀 YOLO-World Modeli yükleniyor...")
        # YOLOv8s-world modelini indirir ve yükler (daha hafiftir)
        self.model = YOLO('yolov8s-world.pt')
        print("👀 Gözler açıldı!")

    def ne_ariyorsun(self, aranacaklar_listesi):
        """
        Modelin ne arayacağını ayarlar (Open-Vocabulary özelliği)
        Örnek liste: ["kırmızı araba", "gözlüklü adam", "kedi"]
        """
        self.model.set_classes(aranacaklar_listesi)

    def analiz_et(self, frame):
        # Görüntü üzerinde tahmin yap
        results = self.model.predict(frame, conf=0.25, verbose=False)
        return results[0]