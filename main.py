import cv2
from goz import AkilliGoz
from hafiza import HafizaMerkezi
import time

def sistem_baslat():
    # 1. Modülleri Başlat
    goz = AkilliGoz()
    hafiza = HafizaMerkezi()

    # 2. NE ARAYACAĞIMIZI BURAYA YAZIYORUZ (Sihir burada!)
    # Eski sistemde kodla uğraşıyorduk, şimdi listeye yazıyoruz.
    aranacaklar = ["person", "red car", "laptop", "cat"] 
    # Not: YOLO-World İngilizce promptlarla daha iyi çalışır ama Türkçe de deneyebiliriz.
    
    goz.ne_ariyorsun(aranacaklar)

    # 3. Kamerayı Aç (0: Webcam, veya RTSP linki)
    cap = cv2.VideoCapture(0) 

    print("🚀 Sistem Aktif! Çıkmak için 'q' tuşuna bas.")

    son_kayit_zamani = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Tespiti Yap
        sonuc = goz.analiz_et(frame)
        
        # Tespit edilenleri kutu içine al ve ekrana çiz
        plotted_frame = sonuc.plot()

        # Tespit edilen nesneleri kontrol et ve Hafızaya At
        for box in sonuc.boxes:
            sinif_id = int(box.cls[0])
            nesne_adi = sonuc.names[sinif_id]
            guven = float(box.conf[0])

            # Ekrana yazdır
            # print(f"Tespit: {nesne_adi} - Oran: {guven}")

            # Veritabanını şişirmemek için her saniye log atmayalım
            # Sadece önemli veya yüksek güvenli olanları kaydedebiliriz
            # Şimdilik örnek olsun diye hepsini gönderiyoruz:
            hafiza.kaydet(nesne_adi, guven * 100)

        # Görüntüyü Göster
        cv2.imshow("YOLO-World + ChromaDB", plotted_frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    sistem_baslat()