#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
İş Yerinde Bahane Fabrikası
Tamamen gereksiz, abartılı ciddi, gerçekten çalışan bir bahane üretim sistemi.
"""

import random
import time

bahaneler = [
    "Sunucu yıldızlararası manyetik fırtına yüzünden reboot oluyor, 3-5 iş günü sürer.",
    "Kedi klavyenin üstüne oturdu, commit'ler kayboldu, kurtarma operasyonu devam ediyor.",
    "Kahve makinesi varolusal kriz yaşıyor, ben de onunla empati kuruyorum.",
    "Bugün kuantum tünelleme etkisiyle ofise gelemem, moleküllerim dağıldı.",
    "Toplantı notlarını yazarken kalem felsefi bir kriz geçirdi, silindi.",
    "İnternet sağlayıcım özgürlük istiyor, bağlantıyı kesti.",
    "Deadline'a yetişmek için zamanın kendisiyle pazarlık yapıyorum, henüz cevap yok.",
    "Bu görevi yaparsam evrenin termodinamik dengesi bozulur, sorumluluk almam.",
    "Kod yazarken bir şeyler hissettim, şimdi duygularımla başa çıkmaya çalışıyorum.",
    "Patronun hayaliyle telepatik iletişim kurdum, görevi iptal etti."
]

def bahane_uret(adet=1):
    print("\n🏭 BAHANE FABRİKASI ÜRETİM HATTI BAŞLATILIYOR...")
    print("=" * 50)
    for i in range(adet):
        time.sleep(random.uniform(0.5, 1.5))
        secilen = random.choice(bahaneler)
        print(f"📋 Bahane #{i+1}: {secilen}")
        print("   (Bu bahane %100 profesyonel ve geçerlidir.)")
    print("=" * 50)
    print("Üretim tamamlandı. İş yerinde kullanımınız için teşekkürler.\n")

# Gizli not: bazen sistemin kendisi de bahane üretir.
# Base64 gizlisi: c2l5YXNldCBkZSBiaXIgYmFoYW5lIHTDvHLDvGRpciBhc2zEsW5kYQ==
# (decode edersen anlarsın, etmezsen de sorun değil, zaten bahane)

if __name__ == "__main__":
    print("Hoş geldiniz, değerli çalışan. Bugün kaç adet bahane sipariş etmek istersiniz?")
    try:
        adet = int(input("Adet (1-5): ") or "1")
        adet = max(1, min(5, adet))
    except:
        adet = 1
    bahane_uret(adet)
    print("Fabrika kapanış saati geldi. Yine bekleriz.")
