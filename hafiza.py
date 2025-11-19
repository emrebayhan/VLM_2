import chromadb
from sentence_transformers import SentenceTransformer
import datetime

class HafizaMerkezi:
    def __init__(self):
        # Veritabanı istemcisini oluştur
        self.client = chromadb.PersistentClient(path="./chroma_db")
        self.collection = self.client.get_or_create_collection(name="video_loglari") # İsim değişti
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

    def kaydet(self, nesne_adi, saniye, video_adi):
        # Saniyeyi DK:SN formatına çevirelim
        dakika = int(saniye // 60)
        sn = int(saniye % 60)
        zaman_damgasi = f"{dakika:02d}:{sn:02d}"
        
        # Log metni (Aramayı bunun üzerinden yapacağız)
        log_metni = f"{video_adi} videosunun {zaman_damgasi}. saniyesinde {nesne_adi} göründü."
        
        vektor = self.embedding_model.encode(log_metni).tolist()
        
        self.collection.add(
            documents=[log_metni],
            embeddings=[vektor],
            metadatas=[{"saniye": saniye, "zaman": zaman_damgasi, "nesne": nesne_adi}],
            ids=[f"log_{datetime.datetime.now().timestamp()}_{saniye}"]
        )
        print(f"💾 Kaydedildi: {zaman_damgasi} -> {nesne_adi}")

    def sorgula(self, soru_cumlesi, n_sonuc=5):
        """Kullanıcının sorusuna en yakın anları getirir"""
        print(f"🕵️ '{soru_cumlesi}' aranıyor...")
        soru_vektoru = self.embedding_model.encode(soru_cumlesi).tolist()
        
        sonuclar = self.collection.query(
            query_embeddings=[soru_vektoru],
            n_results=n_sonuc
        )
        return sonuclar