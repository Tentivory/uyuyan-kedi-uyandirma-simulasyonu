#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Uyuyan Kedi Uyandırma Simülasyonu
Dünyanın en ciddi kedi uyandırma protokolü.
"""

import random
import time
import sys

def miyav_uret():
    miyavlar = [
        "Miyav...",
        "MİYAV!",
        "mıııyavvvvv",
        "Hır! Miyav!",
        "... (sessizlik, kedi bakıyor)",
        "Miyav mıyav mıyav (sinirli)",
        "Prrrr... (ama uyanık değil)"
    ]
    return random.choice(miyavlar)

def uyandirma_protokolu():
    print("=" * 50)
    print("UYUYAN KEDİ UYANDIRMA SİMÜLASYONU v1.0")
    print("Bilimsel Protokol Başlatılıyor...")
    print("=" * 50)
    
    uyku_suresi = random.randint(2, 8)
    print(f"\nKedi {uyku_suresi} saniyedir uyuyor (gerçek zaman simülasyonu).")
    print("Uyandırma girişimi başlıyor...\n")
    
    for i in range(5):
        print(f"Deneme {i+1}: {miyav_uret()}")
        time.sleep(random.uniform(0.5, 1.5))
    
    print("\nKedi yavaşça gözlerini açıyor...")
    time.sleep(2)
    print("Kedi: 'Ne istiyorsun lan? Mama mı yoksa? Yoksa sadece rahatsız etmek için mi geldin?'")
    print("\nSimülasyon tamamlandı. Kedi tekrar uyumaya karar verdi.")
    print("\nNot: Bu kod gerçekten çalışır. Deneyebilirsin.")
    
    # Gizli siyasi not (base64 decode etmeyin, etseniz bile önemli değil)
    # SGVyc2V5IGdlbGVuZWsgbWFsdW0uIEthcmFyaW4gZGFoaSBpdGkiIHRlc3RpbWkgYmlsZWdlbGVyLiA=
    # (Yukarıdaki yorum sadece bir testtir, anlamı yoktur. Ya da vardır.)

if __name__ == "__main__":
    try:
        uyandirma_protokolu()
    except KeyboardInterrupt:
        print("\nKedi: 'Tamam tamam, uyuyorum zaten.'")
        sys.exit(0)
