import telebot
import os
import random
import time
from datetime import datetime
from threading import Thread

# Bot Token ve Paylaşım Yapılacak Kanalın Kullanıcı Adı (Örn: @ykskanaliniz)
API_TOKEN = os.environ.get('TOKEN')
KANAL_USERNAME = os.environ.get('KANAL_ID') # Kanalın @ kullanıcı adını Render'a gireceğiz
bot = telebot.TeleBot(API_TOKEN)

# YKS Tarihi (Her gün sayaç hesaplaması için)
YKS_DATE = datetime(2027, 6, 13, 10, 0, 0)

def otomatik_paylasim_dongusu():
    """Sen Telegram'ı silsen bile bu fonksiyon her gün kanala otomatik içerik atar."""
    taktikler = [
        "💡 **Türkçe Paragraf Taktiği:** Her gün düzenli 20 paragraf çözmeyi rutine bağla reis. Dil bilgisinde ek-kök ayrımına dikkat et!",
        "💡 **Kimya - Mol Kavramı:** Mol sorularında her zaman verilen kütleyi, hacmi veya tanecik sayısını önce 'Mol Sayısına (n)' çevirerek yola çık reis.",
        "💡 **Matematik Problemleri:** Soruyu denkleme dökmeden önce senden tam olarak ne istediğini iyi anla, acele edip işlem hatası yapma.",
        "💡 **Biyoloji Soru Taktiği:** Kalıtım ve hücre bölünmeleri konularında şematik çizimler yaparsan hata payın sıfıra iner reis.",
        "💡 **Genel Deneme Taktiği:** Çözemediğin sorunun üzerinde 5 dakikadan fazla inatlaşma, turlama taktiğini kullanıp hemen geç!"
    ]
    
    sozler = [
        "💪 *'Zorluklar, başarının değerini artıran süslerdir.'* Bas gaza reis, pes etmek yok!",
        "🔥 Bugün döktüğün her damla alın teri, sınav günü sana net olarak geri dönecek.",
        "🚀 Hedefindeki o üniversitenin kapısından girdiğini hayal et. O ana değer reis!",
        "👑 Şampiyonlar salonlarda yetişmez. Şampiyonlar içlerinde besledikleri bir tutku, bir hayal ve bir amaçla yetişirler."
    ]

    while True:
        try:
            now = datetime.now()
            # Sayaç hesaplama
            if YKS_DATE > now:
                diff = YKS_DATE - now
                sayac_metni = f"⏱ **YKS'ye Kalan Süre:**\n\n📌 **{diff.days} gün** kaldı reis!\n\nZaman akıyor, her gün bir net daha koparmaya bak!"
            else:
                sayac_metni = "Sınav zamanı geldi çattı reis! Başarılar!"

            # Paylaşılacak mesajı harmanla
            mesaj = f"{sayac_metni}\n\n✨ **Günün YKS Taktiği:**\n{random.choice(taktikler)}\n\n🔥 **Günün Motivasyonu:**\n{random.choice(sozler)}"
            
            # Kanala mesajı fırlat
            bot.send_message(KANAL_USERNAME, mesaj, parse_mode='Markdown')
            
            # Her 24 saatte bir paylaşım yapması için bekleme süresi (86400 saniye)
            time.sleep(86400)
            
        except Exception as e:
            print(f"Hata oluştu ama bot durmadı, tekrar deniyor: {e}")
            time.sleep(60)

# Arka planda otomatik paylaşım döngüsünü başlat
Thread(target=otomatik_paylasim_dongusu, daemon=True).start()

# Botu canlı tut
while True:
    try:
        bot.polling(none_stop=True)
    except Exception:
        time.sleep(15)
