from hafiza import HafizaMerkezi

def sohbet_baslat():
    hafiza = HafizaMerkezi()
    
    print("\n🤖 VİDEO ASİSTANI: Videoyu izledim, her şeyi hatırlıyorum. Sor bakalım!")
    print("---------------------------------------------------------------")
    
    while True:
        soru = input("\nSoru (Çıkmak için 'q'): ")
        if soru.lower() == 'q':
            break
            
        cevaplar = hafiza.sorgula(soru)
        
        if cevaplar['documents']:
            print("\nBulduğum Anlar:")

            for i in range(len(cevaplar['documents'][0])):
                metin = cevaplar['documents'][0][i]
                score = cevaplar['distances'][0][i] 
                print(f" - {metin}")
        else:
            print("Bununla ilgili bir şey hatırlamıyorum.")

if __name__ == "__main__":
    sohbet_baslat()