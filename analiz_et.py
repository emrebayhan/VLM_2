import cv2
from goz import AkilliGoz
from hafiza import HafizaMerkezi

def videoyu_tara(video_yolu):
    print(f"🎞️ Video analizi başlıyor: {video_yolu}")
    
    goz = AkilliGoz()
    hafiza = HafizaMerkezi()
    
    goz.ne_ariyorsun(["red car", "person", "dog", "cat", "truck"])

    cap = cv2.VideoCapture(video_yolu)
    fps = cap.get(cv2.CAP_PROP_FPS) 
    
    frame_sayaci = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break 

        if frame_sayaci % int(fps) == 0:
            mevcut_saniye = frame_sayaci / fps
            
            sonuc = goz.analiz_et(frame)
            
            for box in sonuc.boxes:
                sinif_id = int(box.cls[0])
                nesne_adi = sonuc.names[sinif_id]
                guven = float(box.conf[0])
                
                if guven > 0.30: 
                    hafiza.kaydet(nesne_adi, mevcut_saniye, video_yolu)
            
           
            cv2.imshow("Analiz Ekranı", sonuc.plot())
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        frame_sayaci += 1

    cap.release()
    cv2.destroyAllWindows()
    print("✅ Analiz tamamlandı! Tüm veriler hafızaya atıldı.")

if __name__ == "__main__":
    videoyu_tara("test_video.mp4")