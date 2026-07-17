import telebot
import os
import time
import requests
import xml.etree.ElementTree as ET
from threading import Thread

# Bot Token ve Kanal Kullanıcı Adı (Render'dan girilecek)
API_TOKEN = os.environ.get('TOKEN')
KANAL_KULLANICI_ADI = os.environ.get('KANAL_ID')
bot = telebot.TeleBot(API_TOKEN)

# Türkiye ve Dünya gündemi için en temiz RSS haber kaynaklarından biri
RSS_URL = "https://www.cumhuriyet.com.tr/rss/son-dakika"

# Aynı haberi tekrar paylaşıp akışı bozmasın diye hafıza listesi
paylasilan_haberler = set()

def haber_yakala_ve_firlat():
    global paylasilan_haberler
    while True:
        try:
            response = requests.get(RSS_URL, timeout=10)
            if response.status_code == 200:
                root = ET.fromstring(response.content)
                
                # En sıcak gelişmeyi ilk yakalamak için haberleri tersten tarıyoruz
                items = root.findall('.//item')
                for item in reversed(items):
                    baslik = item.find('title').text if item.find('title') is not None else ""
                    link = item.find('link').text if item.find('link') is not None else ""
                    acıklama = item.find('description').text if item.find('description') is not None else ""
                    
                    if link and link not in paylasilan_haberler:
                        
                        # Haberin fotoğrafını RSS etiketlerinden çekiyoruz
                        foto_url = None
                        enclosure = item.find('enclosure')
                        if enclosure is not None:
                            foto_url = enclosure.get('url')
                        
                        # HTML temizliği ve gönderdiğin örnekteki gibi temiz metin şablonu
                        temiz_acıklama = acıklama.replace("<p>", "").replace("</p>", "").strip()[:300]
                        
                        # Tam olarak senin attığın fotoğraftaki o jilet gibi duran şablon:
                        mesaj_metni = f"🔴 **{baslik}**\n\n{temiz_acıklama}\n\n👉 **Detaylar:** {link}"
                        
                        # Fotoğrafı varsa fotoğraflı, yoksa sadece metin fırlatır
                        if foto_url:
                            bot.send_photo(KANAL_KULLANICI_ADI, foto_url, caption=mesaj_metni, parse_mode='Markdown')
                        else:
                            bot.send_message(KANAL_KULLANICI_ADI, mesaj_metni, parse_mode='Markdown')
                        
                        paylasilan_haberler.add(link)
                        
                        # Kanala arka arkaya yığılma olmasın diye haberler arası 45 saniye bekle
                        time.sleep(45)
                        
        except Exception as e:
            print(f"Haber çekilirken bir hata oluştu: {e}")
            
        # Yeni son dakika haberi düşmüş mü diye her 3 akadakada bir sistemi tara
        time.sleep(180)

# Arka planda sistemi tetikle
Thread(target=haber_yakala_ve_firlat, daemon=True).start()

# Botu 7/24 kesintisiz uyanık tut
while True:
    try:
        bot.polling(none_stop=True)
    except Exception as e:
        time.sleep(15)
