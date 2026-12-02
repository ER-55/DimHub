#!/usr/bin/env python3
"""DİM Hub yeniləməsi: 2026 I qrup Rİ balları + yeni ehtimal dərəcələri.

İstifadə (DimHub qovluğunda):   python3 apply_dimhub_update.py
Əvvəl köhnə fayllar backup_before_ri2026/ qovluğuna kopyalanır.
"""
import os, re, shutil, sys

HERE = os.getcwd()
for need in ("index.html", "script.js", "style.css"):
    if not os.path.exists(os.path.join(HERE, need)):
        sys.exit("Bu skripti DimHub qovluğunda işlət (index.html tapılmadı).")

BLOCK = r"""@Bakı Dövlət Universiteti
Fizika müəllimliyi | 315.4 | 315.4
Fizika müəllimliyi (tədris ingilis dilində) | 366.4 | 366.4
İnformatika (rəqəmsal bacarıqlar) müəllimliyi | 335 | 335
Riyaziyyat müəllimliyi | 486.8 | 486.8
Riyaziyyat müəllimliyi (tədris ingilis dilində) | 577 | 577
Fizika | 274.9 | 274.9
Fizika (tədris ingilis dilində) | 250 | 284.9
Geologiya | 234.1 | 234.1
Kompüter elmləri | 406.3 | 406.3
Kompüter elmləri (tədris ingilis dilində) | 502 | 502
Mexanika | 239.2 | 239.2
Riyaziyyat | 362.5 | 362.5
Riyaziyyat (tədris ingilis dilində) | 467.4 | 467.4
Ekologiya mühəndisliyi | 231.7 | 243.4
Geologiya və geofizika mühəndisliyi | 208.2 | 208.2
Geomatika və geodeziya mühəndisliyi | 200 | 209.9
Geomatika və geodeziya mühəndisliyi — subbakalavrlar üzrə | 89.4 | 89.4
İnformasiya təhlükəsizliyi | 458.2 | 458.2
Kimya mühəndisliyi | 353 | 437.1
Kimya mühəndisliyi (tədris ingilis dilində) | 407.8 | 439.9
Qida mühəndisliyi | 351.4 | 351.4
Meliorasiya mühəndisliyi | 198.9 | 240.7
Mədən mühəndisliyi | 200 | 207.5
Mədən mühəndisliyi — subbakalavrlar üzrə | 68.9 | 70.6
Mühəndislik fizikası | 264.4 | 264.4
Torpaqşünaslıq və aqrokimya | 235.2 | 235.2
Yerquruluşu və daşınmaz əmlakın kadastrı | 269.5 | 269.5
Riyaziyyat müəllimliyi (Qazax filialı) | 219.7 | 417.5
Riyaziyyat və informatika (rəqəmsal bacarıqlar) müəllimliyi (Qazax filialı) | 251.1 | 251.1

@Azərbaycan Dövlət Neft və Sənaye Universiteti
Fizika (tədris ingilis dilində) | 250 | 260.5
Kompüter elmləri | 451.6 | 451.6
Kompüter elmləri (tədris ingilis dilində) | 564.5 | 564.5
Riyaziyyat (tədris ingilis dilində) | 364.2 | 364.2
Cihaz mühəndisliyi | 260.4 | 260.4
Cihaz mühəndisliyi (tədris ingilis dilində) | 315.3 | 315.3
Data analitikası (tədris ingilis dilində) | 516.2 | 516.2
Ekologiya mühəndisliyi | 247.8 | 249.2
Ekologiya mühəndisliyi (tədris ingilis dilində) | 275.6 | 279
Elektrik və elektronika mühəndisliyi | 328.9 | 328.9
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 426 | 426
Energetika mühəndisliyi | 263.3 | 263.3
Energetika mühəndisliyi (tədris ingilis dilində) | 385 | 385
Geologiya və geofizika mühəndisliyi | 250.1 | 250.1
Geologiya və geofizika mühəndisliyi (tədris ingilis dilində) | 246.4 | 246.4
Həyat fəaliyyətinin təhlükəsizliyi mühəndisliyi | 256.1 | 256.1
İnformasiya texnologiyaları | 460.3 | 460.3
İnformasiya texnologiyaları (tədris ingilis dilində) | 540.7 | 540.7
İnformasiya təhlükəsizliyi | 492 | 492
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 574.3 | 574.3
Kimya mühəndisliyi | 451.5 | 451.5
Kimya mühəndisliyi (tədris ingilis dilində) | 561.4 | 561.4
Kompüter mühəndisliyi | 425 | 425
Kompüter mühəndisliyi (tədris ingilis dilində) | 506.3 | 506.3
Qida mühəndisliyi | 344.5 | 344.5
Qida mühəndisliyi (tədris ingilis dilində) | 381.9 | 381.9
Logistika və nəqliyyat texnologiyaları mühəndisliyi | 315.8 | 315.8
Logistika və nəqliyyat texnologiyaları mühəndisliyi (tədris ingilis dilində) | 379 | 379
Maşın mühəndisliyi (tədris ingilis dilində) | 200 | 256
Materiallar mühəndisliyi (tədris ingilis dilində) | 200 | 257.5
Mexanika mühəndisliyi | 261.5 | 261.5
Mexanika mühəndisliyi (tədris ingilis dilində) | 311.3 | 311.3
Mexatronika və robototexnika mühəndisliyi | 333.4 | 347.4
Mexatronika və robototexnika mühəndisliyi (tədris ingilis dilində) | 396.5 | 396.5
Mədən mühəndisliyi | 200 | 210.2
Mədən mühəndisliyi — subbakalavrlar üzrə | 87.8 | 87.8
Mədən mühəndisliyi (tədris ingilis dilində) | 200 | 318.8
Neft-qaz mühəndisliyi | 426.8 | 426.8
Neft-qaz mühəndisliyi (tədris ingilis dilində) | 505.4 | 505.4
Proseslərin avtomatlaşdırılması mühəndisliyi | 357.7 | 357.7
Proseslərin avtomatlaşdırılması mühəndisliyi (tədris ingilis dilində) | 414.5 | 414.5
Radiotexnika və telekommunikasiya mühəndisliyi | 258.3 | 258.3
Radiotexnika və telekommunikasiya mühəndisliyi (tədris ingilis dilində) | 277.6 | 277.6
Sənaye mühəndisliyi | 321.6 | 321.6
Sənaye mühəndisliyi (tədris ingilis dilində) | 432.1 | 432.1

@Azərbaycan Texniki Universiteti
Kompüter elmləri | 407.8 | 407.8
Kompüter elmləri (tədris ingilis dilində) | 505.2 | 505.2
Aerokosmik mühəndislik | 217.7 | 243.1
Cihaz mühəndisliyi | 241.7 | 241.7
Data analitikası | 313.3 | 504.5
Data analitikası (tədris ingilis dilində) | 351.5 | 496.2
Ekologiya mühəndisliyi | 219.1 | 246.9
Elektrik və elektronika mühəndisliyi (tədris türk dilində) | - | 317.9
Elektrik və elektronika mühəndisliyi | 289.2 | 289.2
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 321.5 | 321.5
Energetika mühəndisliyi | 256.9 | 256.9
İnformasiya texnologiyaları | 410.5 | 410.5
İnformasiya texnologiyaları (tədris ingilis dilində) | 515 | 515
İnformasiya təhlükəsizliyi | - | 489.1
İnformasiya təhlükəsizliyi | 437.7 | 437.7
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 534.2 | 534.2
Kimya mühəndisliyi | - | 445.9
Kimya mühəndisliyi | 296.2 | 439.7
Kimya mühəndisliyi (tədris ingilis dilində) | 200 | 446
Kompüter mühəndisliyi | 379.7 | 379.7
Kompüter mühəndisliyi (tədris ingilis dilində) | - | 509.4
Kompüter mühəndisliyi (tədris ingilis dilində) | 468.8 | 468.8
Qida mühəndisliyi | 333.3 | 333.3
Logistika və nəqliyyat texnologiyaları mühəndisliyi | 277.8 | 277.8
Maşın mühəndisliyi | - | 206.7
Maşın mühəndisliyi — subbakalavrlar üzrə | - | 88.2
Maşın mühəndisliyi | 200 | 202.2
Maşın mühəndisliyi — subbakalavrlar üzrə | 88.8 | 88.8
Materiallar mühəndisliyi | - | 207.4
Materiallar mühəndisliyi | 200 | 211
Mexatronika və robototexnika mühəndisliyi | 307.9 | 347.4
Mexatronika və robototexnika mühəndisliyi (tədris ingilis dilində) | 351.4 | 351.4
Metallurgiya mühəndisliyi | 200 | 277.5
Metallurgiya mühəndisliyi — subbakalavrlar üzrə | 60.5 | 60.5
Mədən mühəndisliyi | 200 | 202.8
Mədən mühəndisliyi — subbakalavrlar üzrə | 51 | 75.2
Mühəndislik fizikası | 200 | 205.5
Nəqliyyat mühəndisliyi | 207.1 | 207.1
Proqram təminatı mühəndisliyi | 318.5 | 463.2
Proseslərin avtomatlaşdırılması mühəndisliyi | 347.5 | 347.5
Proseslərin avtomatlaşdırılması mühəndisliyi (tədris ingilis dilində) | 357.6 | 357.6
Radiotexnika və telekommunikasiya mühəndisliyi | 244.1 | 244.4
Radiotexnika və telekommunikasiya mühəndisliyi (tədris ingilis dilində) | 272.3 | 275.2
Sənaye mühəndisliyi | 297.3 | 297.3
Xüsusi rabitə vasitələri mühəndisliyi | - | 235.1
Silah sistemləri mühəndisliyi | - | 259.5
Sistemlər mühəndisliyi | - | 365.6

@Azərbaycan Memarlıq və İnşaat Universiteti
Ekologiya mühəndisliyi | 210.9 | 243.2
Ekologiya mühəndisliyi (tədris ingilis dilində) | 260.5 | 272.7
Elektrik və elektronika mühəndisliyi | 271.7 | 271.7
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 300.1 | 300.1
Geomatika və geodeziya mühəndisliyi | 200 | 210.7
Geomatika və geodeziya mühəndisliyi — subbakalavrlar üzrə | 87.7 | 87.7
Həyat fəaliyyətinin təhlükəsizliyi mühəndisliyi | 230.8 | 230.8
İnformasiya texnologiyaları | 372.2 | 372.2
İnformasiya texnologiyaları (tədris ingilis dilində) | 423.4 | 423.4
İnformasiya təhlükəsizliyi | 404.2 | 404.2
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 456.2 | 456.2
İnşaat mühəndisliyi | 302.6 | 302.6
İnşaat mühəndisliyi (tədris ingilis dilində) | 370.8 | 370.8
İnşaat mühəndisliyi (tədris ingilis dilində) | 377.9 | 377.9
Kommunikasiya sistemləri mühəndisliyi | 200 | 203.2
Kommunikasiya sistemləri mühəndisliyi — subbakalavrlar üzrə | 84.7 | 84.7
Kommunikasiya sistemləri mühəndisliyi (tədris ingilis dilində) | 200 | 270
Logistika və nəqliyyat texnologiyaları mühəndisliyi | 268.3 | 268.3
Maşın mühəndisliyi | 200 | 226.8
Maşın mühəndisliyi — subbakalavrlar üzrə | 85.2 | 85.2
Materiallar mühəndisliyi | 200 | 226.6
Materiallar mühəndisliyi — subbakalavrlar üzrə | 76.9 | 76.9
Mexanika mühəndisliyi | 244.3 | 244.7
Meliorasiya mühəndisliyi | 206.3 | 223.4
Neft-qaz mühəndisliyi | 253.6 | 389.5
Nəqliyyat mühəndisliyi | 200 | 202.5
Nəqliyyat mühəndisliyi — subbakalavrlar üzrə | 92.9 | 92.9
Nəqliyyat tikintisi mühəndisliyi | 200 | 209.8
Nəqliyyat tikintisi mühəndisliyi — subbakalavrlar üzrə | 80.4 | 80.4
Proseslərin avtomatlaşdırılması mühəndisliyi | 340.8 | 340.8
Sənaye mühəndisliyi | 293.2 | 293.2
Şəhərsalma | 266.1 | 266.1
Daşınmaz əmlakın idarə olunması | 200 | 265.5
Yerquruluşu və daşınmaz əmlakın kadastrı | 244.5 | 244.5
Yerquruluşu və daşınmaz əmlakın kadastrı (qiyabi) | 213.8 | 233.8
Memarlıq | 279.3 | 279.3
Memarlıq (tədris ingilis dilində) | 361 | 361

@Azərbaycan Dövlət Pedaqoji Universiteti
Fizika müəllimliyi | 258 | 294.7
Fizika müəllimliyi (tədris ingilis dilində) | 200 | 300.4
İnformatika (rəqəmsal bacarıqlar) müəllimliyi | 312.4 | 312.4
İnformatika (rəqəmsal bacarıqlar) müəllimliyi (tədris ingilis dilində) | 320.9 | 320.9
Riyaziyyat müəllimliyi | 354.2 | 406.3
Riyaziyyat müəllimliyi (tədris ingilis dilində) | 200 | 414.5
Riyaziyyat və fizika müəllimliyi | 431.6 | 475
Riyaziyyat və informatika (rəqəmsal bacarıqlar) müəllimliyi | 366.5 | 366.5
Texnologiya müəllimliyi | 201.3 | 217.5
Fizika müəllimliyi (Şamaxı filialı) | 200 | -
Riyaziyyat və informatika (rəqəmsal bacarıqlar) müəllimliyi (Şamaxı filialı) | 260.4 | 260.4
Riyaziyyat və informatika (rəqəmsal bacarıqlar) müəllimliyi (Şəki filialı) | 261.3 | 261.3
Fizika müəllimliyi (Ağcabədi filialı) | 200 | 296.8
Riyaziyyat müəllimliyi (Ağcabədi filialı) | 250.8 | 444.9
Riyaziyyat və informatika (rəqəmsal bacarıqlar) müəllimliyi (Ağcabədi filialı) | 251.7 | 251.7
Aqronomluq (Cəlilabad filialı) | 150 | 181.6
Aqronomluq (Cəlilabad filialı) — subbakalavrlar üzrə | 80.2 | -
Riyaziyyat müəllimliyi (Quba filialı) | 235.1 | 457.1
Riyaziyyat və informatika (rəqəmsal bacarıqlar) müəllimliyi (Quba filialı) | 276.8 | 276.8
Aqronomluq (Quba filialı) | 194.2 | 194.2

@Azərbaycan Dövlət İqtisad Universiteti
Kompüter elmləri | 570.6 | 570.6
Ekologiya mühəndisliyi | 299.5 | 299.5
Elektrik və elektronika mühəndisliyi | 410.1 | 410.1
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 428.4 | 428.4
İnformasiya texnologiyaları | 570.5 | 570.5
İnformasiya texnologiyaları (tədris ingilis dilində) | 625.9 | 625.9
İnformasiya təhlükəsizliyi | 591.3 | 591.3
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 635.1 | 635.1
Kompüter mühəndisliyi | 551.1 | 551.1
Kompüter mühəndisliyi (tədris ingilis dilində) | 615.9 | 615.9
Qida mühəndisliyi | 361.4 | 361.4
Qida mühəndisliyi | 378.7 | 378.7
Maşın mühəndisliyi | 200 | 217.2
Maşın mühəndisliyi — subbakalavrlar üzrə | 90.7 | 90.7
Materiallar mühəndisliyi | 200 | 220.8
Materiallar mühəndisliyi — subbakalavrlar üzrə | 87.8 | 87.8
Sənaye mühəndisliyi | 345.3 | 345.3
İnformasiya texnologiyaları (Zaqatala filialı) | 270.1 | 271.6

@Bakı Mühəndislik Universiteti
Fizika | 250 | 258.3
Fizika (tədris ingilis dilində) | 250 | 257.3
Kompüter elmləri | 394 | 394
Kompüter elmləri (tədris ingilis dilində) | 488.7 | 488.7
Kompüter elmləri (tədris ingilis dilində) | 527 | 527
Riyaziyyat (tədris ingilis dilində) | 329.5 | 329.5
Data analitikası (tədris ingilis dilində) | 361.5 | 501.5
Ekologiya mühəndisliyi | 209.8 | 262.5
Ekologiya mühəndisliyi (tədris ingilis dilində) | 228.9 | 258.2
Elektrik və elektronika mühəndisliyi | 259.9 | 259.9
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 316.9 | 316.9
Energetika mühəndisliyi | 232.7 | 232.9
İnformasiya texnologiyaları | 392.3 | 392.3
İnformasiya texnologiyaları (tədris ingilis dilində) | 467.5 | 467.5
İnformasiya təhlükəsizliyi | 443.4 | 443.4
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 553.6 | 553.6
İnşaat mühəndisliyi | 289.5 | 289.5
İnşaat mühəndisliyi (tədris ingilis dilində) | 200 | 226.5
Kimya mühəndisliyi | 316.3 | 438.5
Kimya mühəndisliyi (tədris ingilis dilində) | 485.7 | 485.7
Kommunikasiya sistemləri mühəndisliyi | 200 | 223.3
Kommunikasiya sistemləri mühəndisliyi — subbakalavrlar üzrə | 83.5 | 83.5
Kompüter mühəndisliyi | 389.9 | 389.9
Kompüter mühəndisliyi (tədris ingilis dilində) | 493.4 | 493.4
Qida mühəndisliyi | 318.6 | 323.3
Logistika və nəqliyyat texnologiyaları mühəndisliyi | 247.9 | 248.2
Logistika və nəqliyyat texnologiyaları mühəndisliyi (tədris ingilis dilində) | 284.5 | 285.7
Maşın mühəndisliyi | 200 | 204.5
Maşın mühəndisliyi — subbakalavrlar üzrə | 79.6 | 79.6
Mexanika mühəndisliyi | 234.9 | 239
Mexanika mühəndisliyi (tədris ingilis dilində) | 267.4 | 267.4
Mexanika mühəndisliyi (tədris ingilis dilində) | 239.7 | 289.3
Mexatronika və robototexnika mühəndisliyi | 300.4 | 348.6
Memarlıq | 200 | 276
Memarlıq — subbakalavrlar üzrə | 88.8 | -
Memarlıq (tədris ingilis dilində) | 290 | 290
Nəqliyyat mühəndisliyi | 200 | 214.7
Nəqliyyat mühəndisliyi — subbakalavrlar üzrə | 91.5 | 91.5
Nəqliyyat tikintisi mühəndisliyi | 200 | 251
Nəqliyyat tikintisi mühəndisliyi — subbakalavrlar üzrə | 75.9 | 75.9
Proqram təminatı mühəndisliyi | 303.4 | 521.8
Proseslərin avtomatlaşdırılması mühəndisliyi | 346.5 | 346.5
Proseslərin avtomatlaşdırılması mühəndisliyi (tədris ingilis dilində) | 360.9 | 360.9
Radiotexnika və telekommunikasiya mühəndisliyi | 229.4 | 229.6
Sənaye mühəndisliyi | 200 | 279
Sənaye mühəndisliyi — subbakalavrlar üzrə | 87.1 | -
Sənaye mühəndisliyi (tədris ingilis dilində) | 237.6 | 291.4
Şəhərsalma | 200 | 230.2
Şərabçılıq | 183.3 | 183.9

@Azərbaycan Respublikası Prezidenti yanında Dövlət İdarəçilik Akademiyası
Kompüter elmləri | 519.2 | 519.2

@ADA Universiteti
Kompüter elmləri (tədris ingilis dilində) | - | 697.5
Kompüter elmləri (tədris ingilis dilində) | 590.6 | -
Riyaziyyat (tədris ingilis dilində) | - | 621.9
Riyaziyyat (tədris ingilis dilində) | 422 | -
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 538.1 | -
İnformasiya texnologiyaları (tədris ingilis dilində) | - | 662.1
İnformasiya texnologiyaları (tədris ingilis dilində) | 400 | -
Kənd təsərrüfatı texnologiyaları (tədris ingilis dilində) | 390.1 | -
Kompüter mühəndisliyi (tədris ingilis dilində) | - | 656.2
Kompüter mühəndisliyi (tədris ingilis dilində) | 463.6 | -
Qida texnologiyaları (tədris ingilis dilində) | 412.5 | -
Memarlıq (tədris ingilis dilində) | 514.1 | -
Şəhərsalma (tədris ingilis dilində) | 400 | -
Heyvandarlıq (tədris ingilis dilində) | 400 | -
Heyvandarlıq (tədris ingilis dilində) — subbakalavrlar üzrə | 91 | -
Heyvandarlıq (tədris ingilis dilində) | 300 | -

@Azərbaycan Dövlət Rəssamlıq Akademiyası
Memarlıq (tədris Azərbaycan dilində) | 200 | 281.4
Memarlıq (tədris Azərbaycan dilində) — subbakalavrlar üzrə | 88.4 | -

@Azərbaycan Turizm və Menecment Universiteti
Qida mühəndisliyi | 246.7 | 289.8

@Milli Aviasiya Akademiyası
Aerokosmik mühəndislik | 318.2 | 318.2
Aerokosmik mühəndislik (tədris ingilis dilində) | 418.8 | 418.8
Aviasiya təhlükəsizliyi mühəndisliyi (tədris ingilis dilində) | 392.8 | 392.8
Cihaz mühəndisliyi | 257 | 257
Cihaz mühəndisliyi (tədris ingilis dilində) | 332 | 332
Ekologiya mühəndisliyi | 248 | 248
Ekologiya mühəndisliyi (tədris ingilis dilində) | 249.8 | 252.8
Elektrik və elektronika mühəndisliyi | 323.3 | 323.3
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 309.3 | 316.4
Energetika mühəndisliyi | 265.4 | 265.4
Hava nəqliyyatının hərəkətinin təşkili mühəndisliyi (tədris ingilis dilində) | - | 430.7
Hava nəqliyyatının hərəkətinin təşkili mühəndisliyi (tədris ingilis dilində) | 400 | -
İnformasiya texnologiyaları | 393.6 | 393.6
İnformasiya texnologiyaları (tədris ingilis dilində) | 449.9 | 449.9
Kompüter mühəndisliyi (tədris ingilis dilində) | 394.5 | 394.5
Logistika və nəqliyyat texnologiyaları mühəndisliyi | 360.7 | 360.7
Logistika və nəqliyyat texnologiyaları mühəndisliyi (tədris ingilis dilində) | 398 | 398
Materiallar mühəndisliyi | 237.8 | 237.8
Mexanika mühəndisliyi | 270.7 | 276
Mexanika mühəndisliyi (tədris ingilis dilində) | 283.2 | 290.3
Mexatronika və robototexnika mühəndisliyi | 347.4 | 347.4
Mexatronika və robototexnika mühəndisliyi (tədris ingilis dilində) | 360.4 | 360.4
Mühəndislik fizikası | 255.3 | 255.3
Proseslərin avtomatlaşdırılması mühəndisliyi | 354.4 | 354.4
Radiotexnika və telekommunikasiya mühəndisliyi (tədris Azərbaycan dilində) | 271.3 | 271.3
Uçuş mühəndisliyi (tədris ingilis dilində) | - | 528
Uçuş mühəndisliyi (tədris ingilis dilində) | 400 | -

@Azərbaycan Dövlət Dəniz Akademiyası
Dəniz naviqasiyası mühəndisliyi | 230.7 | 344.2
Dəniz naviqasiyası mühəndisliyi (qiyabi) | 200 | -
Dəniz naviqasiyası mühəndisliyi (qiyabi) — subbakalavrlar üzrə | 51 | -
Dəniz naviqasiyası mühəndisliyi (tədris ingilis dilində) | 389.2 | 389.2
Elektrik və elektronika mühəndisliyi | 241.2 | 241.2
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 150 | 305.3
Gəmi energetik qurğularının istismarı mühəndisliyi | 251.9 | 275.9
Gəmi energetik qurğularının istismarı mühəndisliyi (qiyabi) | 200 | -
Gəmi energetik qurğularının istismarı mühəndisliyi (qiyabi) — subbakalavrlar üzrə | 70.8 | -
Gəmi energetik qurğularının istismarı mühəndisliyi (tədris ingilis dilində) | 200 | 296.8
Gəmiqayırma və gəmi təmiri mühəndisliyi | 200 | 225.4
Gəmiqayırma və gəmi təmiri mühəndisliyi — subbakalavrlar üzrə | 62.8 | 62.8

@Bakı Ali Neft Məktəbi
Kompüter elmləri (tədris ingilis dilində) | - | 674.1
Kompüter elmləri (tədris ingilis dilində) | 601.1 | -
Data analitikası (tədris ingilis dilində) | - | 652.1
Data analitikası (tədris ingilis dilində) | 400 | -
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | - | 675.9
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 642.9 | -
Kimya mühəndisliyi (tədris ingilis dilində) | - | 669.7
Kimya mühəndisliyi (tədris ingilis dilində) | 581.9 | -
Kompüter mühəndisliyi (tədris ingilis dilində) | - | 658.7
Kompüter mühəndisliyi (tədris ingilis dilində) | 400 | -
Neft-qaz mühəndisliyi (tədris ingilis dilində) | - | 643.2
Neft-qaz mühəndisliyi (tədris ingilis dilində) | 546.8 | -
Proseslərin avtomatlaşdırılması mühəndisliyi (tədris ingilis dilində) | - | 635.2
Proseslərin avtomatlaşdırılması mühəndisliyi (tədris ingilis dilində) | 453 | -

@Dövlət Gömrük Komitəsinin Akademiyası
İnformasiya texnologiyaları (tədris ingilis dilində) | 446.2 | 446.2
İnformasiya təhlükəsizliyi | 457.4 | 457.4

@Türkiyə-Azərbaycan Universiteti
Kompüter mühəndisliyi (tədris ingilis dilində) | - | 578.8
Qida mühəndisliyi (tədris ingilis dilində) | - | 401.7
Sənaye mühəndisliyi (tədris ingilis dilində) | - | 507.1

@Naxçıvan Dövlət Universiteti
Fizika müəllimliyi | 200 | 297.5
Riyaziyyat müəllimliyi | 200 | 463.5
Riyaziyyat müəllimliyi (tədris ingilis dilində) | 200 | 501.1
Riyaziyyat və informatika (rəqəmsal bacarıqlar) müəllimliyi | 261.6 | 261.6
Texnologiya müəllimliyi | 168.8 | 217.3
Fizika | 250 | 279.8
Riyaziyyat | 250 | 262.4
Ekologiya mühəndisliyi | 150 | 294.8
Ekologiya mühəndisliyi — subbakalavrlar üzrə | 72.6 | -
Elektrik və elektronika mühəndisliyi | 179.8 | 250.2
Energetika mühəndisliyi | 200 | 305.3
Energetika mühəndisliyi — subbakalavrlar üzrə | 80.7 | 80.8
İnformasiya texnologiyaları | 280.8 | 280.8
İnformasiya texnologiyaları (tədris türk dilində) | 269.1 | 270.5
İnformasiya təhlükəsizliyi | 356.9 | 356.9
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 428.9 | 428.9
Kimya mühəndisliyi | 200 | 438.9
Kimya mühəndisliyi — subbakalavrlar üzrə | 51 | -
Kompüter mühəndisliyi | 265.1 | 270.9
Kompüter mühəndisliyi (tədris ingilis dilində) | 296.5 | 296.5
Kompüter mühəndisliyi (tədris ingilis dilində) | 309.6 | 309.6
Meliorasiya mühəndisliyi | 150 | -
Meliorasiya mühəndisliyi — subbakalavrlar üzrə | 51 | 78.3
Memarlıq | 200 | 284.1
Memarlıq — subbakalavrlar üzrə | 72.2 | -
Nəqliyyat mühəndisliyi | 200 | 355.7
Nəqliyyat mühəndisliyi — subbakalavrlar üzrə | 85.6 | 85.6
Proseslərin avtomatlaşdırılması mühəndisliyi | 200 | 265.3
Proseslərin avtomatlaşdırılması mühəndisliyi — subbakalavrlar üzrə | 98.1 | -
Torpaqşünaslıq və aqrokimya | - | 150.1
Yerquruluşu və daşınmaz əmlakın kadastrı | 150 | 239.7
Yerquruluşu və daşınmaz əmlakın kadastrı — subbakalavrlar üzrə | 89.3 | -

@Azərbaycan Dövlət Aqrar Universiteti (Gəncə şəhəri)
Aqromühəndislik | - | 177.2
Aqromühəndislik (tədris türk dilində) | 188.7 | -
Elektrik və elektronika mühəndisliyi | 235.3 | 243.5
Energetika mühəndisliyi | 200 | 228.8
Energetika mühəndisliyi — subbakalavrlar üzrə | 87.9 | 87.9
Həyat fəaliyyətinin təhlükəsizliyi mühəndisliyi | 200 | 205.8
Həyat fəaliyyətinin təhlükəsizliyi mühəndisliyi — subbakalavrlar üzrə | 88.9 | 88.9
İnformasiya texnologiyaları (tədris Azərbaycan dilində) | 281.3 | 281.3
Kompüter mühəndisliyi | 276.6 | 276.6
Qida mühəndisliyi (tədris Azərbaycan dilində) | 252.4 | 279
Logistika və nəqliyyat texnologiyaları mühəndisliyi | 220.5 | 224.7
Maşın mühəndisliyi | 200 | -
Maşın mühəndisliyi — subbakalavrlar üzrə | 77.9 | 77.9
Meliorasiya mühəndisliyi | - | 183.4
Şərabçılıq | - | 159.8
Aqronomluq | - | 169.6
Aqronomluq (qiyabi) | - | 172.6
Aqronomluq (tədris türk dilində) | 187.3 | -
Aqronomluq (tədris ingilis dilində) | - | 179.6
Balıqçılıq | - | 150.7
Balıqçılıq (qiyabi) | - | 153.8
Balıqçılıq (qiyabi) — subbakalavrlar üzrə | - | 70.2
Meşəçilik | - | 150.2
Meşəçilik — subbakalavrlar üzrə | - | 85.5
Torpaqşünaslıq və aqrokimya | - | 181.4
Torpaqşünaslıq və aqrokimya (qiyabi) | - | 168.6
Torpaqşünaslıq və aqrokimya (tədris türk dilində) | 167.7 | -
Torpaqşünaslıq və aqrokimya (tədris ingilis dilində) | - | 163.2
Yerquruluşu və daşınmaz əmlakın kadastrı | 213.3 | 232.8
Zoomühəndislik | - | 150.7
Zoomühəndislik (qiyabi) | - | 155.2
Zoomühəndislik (tədris türk dilində) | 150 | -
Zoomühəndislik (tədris türk dilində) — subbakalavrlar üzrə | 85.5 | -

@Gəncə Dövlət Universiteti
Fizika müəllimliyi | 269.2 | 295.8
Riyaziyyat müəllimliyi | 353.4 | 406.7
Riyaziyyat və informatika (rəqəmsal bacarıqlar) müəllimliyi | 349.4 | 349.4
Texnologiya müəllimliyi | 179.1 | 221.1
Kompüter elmləri | 299.8 | 299.8
Ekologiya mühəndisliyi | 171.9 | -
Kimya mühəndisliyi | 200 | 440.4
Kimya mühəndisliyi — subbakalavrlar üzrə | 71.2 | -
Maşın mühəndisliyi | 200 | -
Maşın mühəndisliyi — subbakalavrlar üzrə | 74.3 | 74.6

@Azərbaycan Texnologiya Universiteti (Gəncə şəhəri)
Ekologiya mühəndisliyi | 177 | -
Elektrik və elektronika mühəndisliyi | 205.3 | 208.4
Həyat fəaliyyətinin təhlükəsizliyi mühəndisliyi | 200 | 242.8
Həyat fəaliyyətinin təhlükəsizliyi mühəndisliyi — subbakalavrlar üzrə | 75.5 | 75.5
İnformasiya texnologiyaları | 259.8 | 269
İnformasiya təhlükəsizliyi | 237.9 | 330.5
Kompüter mühəndisliyi | 250.4 | 270.6
Qida mühəndisliyi | 214.3 | 308.5
Logistika və nəqliyyat texnologiyaları mühəndisliyi | 193.2 | 231.4
Maşın mühəndisliyi | 200 | -
Maşın mühəndisliyi — subbakalavrlar üzrə | 73 | 73
Metallurgiya mühəndisliyi | 200 | 234.1
Metallurgiya mühəndisliyi — subbakalavrlar üzrə | 51 | 59.3
Nəqliyyat mühəndisliyi | 200 | -
Nəqliyyat mühəndisliyi — subbakalavrlar üzrə | 86 | 86
Proseslərin avtomatlaşdırılması mühəndisliyi | 226.7 | 266.2
Radiotexnika və telekommunikasiya mühəndisliyi | 173.3 | -
Sənaye mühəndisliyi | 200 | -
Sənaye mühəndisliyi — subbakalavrlar üzrə | 69.7 | -
Şərabçılıq | 150 | 156.4
Şərabçılıq — subbakalavrlar üzrə | 51 | -
Şərabçılıq (tədris ingilis dilində) | 150 | 167.4

@Sumqayıt Dövlət Universiteti
Fizika müəllimliyi | 218.1 | 299
İnformatika (rəqəmsal bacarıqlar) müəllimliyi | 288.9 | 289.2
Riyaziyyat müəllimliyi | 273.8 | 423.9
Riyaziyyat müəllimliyi (tədris ingilis dilində) | 200 | 480.4
Riyaziyyat və informatika (rəqəmsal bacarıqlar) müəllimliyi | 306.8 | 306.8
Fizika | 250 | 277.7
Riyaziyyat | 250 | 259.7
Ekologiya mühəndisliyi | 203 | -
Elektrik və elektronika mühəndisliyi | 221.5 | 222.7
Energetika mühəndisliyi | 200 | 209.6
Energetika mühəndisliyi — subbakalavrlar üzrə | 90.4 | 90.4
İnformasiya texnologiyaları | 310 | 310
İnformasiya təhlükəsizliyi | 290.3 | 327.7
Kimya mühəndisliyi | 200 | 529.6
Kimya mühəndisliyi — subbakalavrlar üzrə | 78.1 | -
Kimya mühəndisliyi | 200 | -
Kimya mühəndisliyi — subbakalavrlar üzrə | 72.5 | -
Kompüter mühəndisliyi | 299.9 | 299.9
Logistika və nəqliyyat texnologiyaları mühəndisliyi | 220.5 | 232.6
Mexanika mühəndisliyi | 219 | 225.8
Mexanika mühəndisliyi | 211.4 | 224.8
Mexatronika və robototexnika mühəndisliyi | 278.4 | -
Neft-qaz mühəndisliyi | 200 | 429.4
Neft-qaz mühəndisliyi — subbakalavrlar üzrə | 85.1 | -
Proseslərin avtomatlaşdırılması mühəndisliyi | 290.8 | 290.8

@Mingəçevir Dövlət Universiteti
Fizika müəllimliyi | 235.3 | 318.3
İnformatika (rəqəmsal bacarıqlar) müəllimliyi | 251.2 | 251.7
Riyaziyyat müəllimliyi | 299.7 | 409.9
Riyaziyyat və informatika (rəqəmsal bacarıqlar) müəllimliyi | 302.2 | 302.2
Texnologiya müəllimliyi | 175.5 | 213.7
Kompüter elmləri | 250 | 295.4
Kompüter elmləri — subbakalavrlar üzrə | 84.7 | -
Kompüter elmləri (tədris ingilis dilində) | 250 | 296.5
Kompüter elmləri (tədris ingilis dilində) — subbakalavrlar üzrə | 91.6 | -
Ekologiya mühəndisliyi | 173 | 279.8
Elektrik və elektronika mühəndisliyi | 216.4 | 236.2
Energetika mühəndisliyi | 200 | 206.7
Energetika mühəndisliyi — subbakalavrlar üzrə | 85.4 | 85.4
Həyat fəaliyyətinin təhlükəsizliyi mühəndisliyi | 200 | 226.5
Həyat fəaliyyətinin təhlükəsizliyi mühəndisliyi — subbakalavrlar üzrə | 78.9 | 78.9
İnformasiya texnologiyaları | 251 | 268.8
İnformasiya təhlükəsizliyi | 242.4 | 327.7
Kompüter mühəndisliyi | 257.7 | 270.5
Nəqliyyat mühəndisliyi | 200 | 330.4
Nəqliyyat mühəndisliyi — subbakalavrlar üzrə | 88.1 | 88.1
Proseslərin avtomatlaşdırılması mühəndisliyi | 216.6 | 265
Sənaye mühəndisliyi | 200 | 279.3
Sənaye mühəndisliyi — subbakalavrlar üzrə | 51 | -

@Lənkəran Dövlət Universiteti
Fizika müəllimliyi | 200 | 295.2
Riyaziyyat müəllimliyi | 213 | 416.2
Riyaziyyat və informatika (rəqəmsal bacarıqlar) müəllimliyi | 292.5 | 292.5
Texnologiya müəllimliyi | 180.4 | 209.2
Aqromühəndislik | - | 168.1
İnformasiya texnologiyaları | 246.5 | 269.5
İnformasiya təhlükəsizliyi | 238 | 331.6
Kompüter mühəndisliyi | 250.6 | 270.6
Qida mühəndisliyi | 193.1 | 287.2
Şərabçılıq | - | 150.7
Şərabçılıq — subbakalavrlar üzrə | - | 58.4
Aqronomluq | - | 164.9
Aqronomluq (qiyabi) | - | 160.2
Meşəçilik | - | 151.9
Meşəçilik — subbakalavrlar üzrə | - | 77.7
Meşəçilik (qiyabi) | - | 153.4
Meşəçilik (qiyabi) — subbakalavrlar üzrə | - | 92.6
Torpaqşünaslıq və aqrokimya | - | 169.5
Torpaqşünaslıq və aqrokimya (qiyabi) | - | 161.5
Zoomühəndislik | - | 150
Zoomühəndislik — subbakalavrlar üzrə | - | 62.3

@Qarabağ Universiteti
Fizika müəllimliyi | - | 353.6
Riyaziyyat müəllimliyi | - | 376.4
Riyaziyyat (tədris ingilis dilində) | - | 400.7
Data analitikası (tədris ingilis dilində) | - | 449.5
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 450 | -
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | - | 502.8
İnşaat mühəndisliyi (tədris ingilis dilində) | 450 | -
Kimya mühəndisliyi (tədris ingilis dilində) | 522.9 | -
Kompüter mühəndisliyi (tədris ingilis dilində) | - | 419.9
Mexanika mühəndisliyi (tədris ingilis dilində) | 450 | -

@Azərbaycan Kooperasiya Universiteti
Ekologiya mühəndisliyi | 191.5 | -
Kompüter mühəndisliyi | 284.8 | 284.8
Qida mühəndisliyi | 217.8 | -
Şərabçılıq | 174.5 | 174.8
Torpaqşünaslıq və aqrokimya | 199.3 | 199.3
Yerquruluşu və daşınmaz əmlakın kadastrı | 187.5 | 233.3

@"Azərbaycan" Universiteti
İnformasiya texnologiyaları | 327.8 | 327.8
İnformasiya təhlükəsizliyi | 296.2 | 328.3
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 302.2 | 326.7
Kompüter mühəndisliyi | 322.1 | 322.1

@Qərbi Kaspi Universiteti
Kompüter elmləri | 303.9 | 303.9
Kompüter elmləri (tədris ingilis dilində) | 328.5 | 328.5
Cihaz mühəndisliyi | 200 | -
Cihaz mühəndisliyi — subbakalavrlar üzrə | 83.1 | 83.1
Ekologiya mühəndisliyi | 181.5 | -
İnformasiya texnologiyaları | 307.6 | 307.6
İnformasiya texnologiyaları (tədris ingilis dilində) | 317 | 317
İnformasiya təhlükəsizliyi | 248 | 348.5
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 280.6 | 329.8
Kompüter mühəndisliyi | 301.7 | 301.7
Kompüter mühəndisliyi (tədris ingilis dilində) | 312.7 | 312.7
Qida mühəndisliyi | 213.2 | -
Mexatronika və robototexnika mühəndisliyi | 267.1 | -
Mexatronika və robototexnika mühəndisliyi (tədris alman dilində) | 239.2 | 348.8
Meşəçilik | 165.1 | 165.1
Yerquruluşu və daşınmaz əmlakın kadastrı | 196 | 232.4

@Xəzər Universiteti
Fizika müəllimliyi | 200 | 311.2
Fizika müəllimliyi (tədris ingilis dilində) | 346.7 | 346.7
Riyaziyyat və informatika (rəqəmsal bacarıqlar) müəllimliyi (tədris Azərbaycan dilində) | 330.3 | 330.3
Kompüter elmləri (tədris ingilis dilində) | 421.3 | 421.3
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 239.4 | 258
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 472.7 | 472.7
İnşaat mühəndisliyi (tədris ingilis dilində) | 200 | 252
İnşaat mühəndisliyi (tədris ingilis dilində) — subbakalavrlar üzrə | 86.5 | 86.5
Kimya mühəndisliyi (tədris ingilis dilində) | 200 | 436.5
Kimya mühəndisliyi (tədris ingilis dilində) — subbakalavrlar üzrə | 51 | -
Kompüter mühəndisliyi (tədris ingilis dilində) | 359.2 | 359.2
Mexanika mühəndisliyi (tədris ingilis dilində) | 221.5 | 232.6
Memarlıq | 200 | 281.6
Memarlıq — subbakalavrlar üzrə | 83.6 | -
Memarlıq (tədris ingilis dilində) | 200 | 280
Memarlıq (tədris ingilis dilində) — subbakalavrlar üzrə | 78.3 | -
Neft-qaz mühəndisliyi (tədris ingilis dilində) | 200 | 390.5
Neft-qaz mühəndisliyi (tədris ingilis dilində) — subbakalavrlar üzrə | 77.8 | -
Radiotexnika və telekommunikasiya mühəndisliyi (tədris ingilis dilində) | 223.5 | 269.3

@Bakı Avrasiya Universiteti
İnformasiya texnologiyaları | 293.6 | 293.6

@"Odlar Yurdu" Universiteti
Riyaziyyat və informatika (rəqəmsal bacarıqlar) müəllimliyi (tədris ingilis dilində) | 272.1 | 272.1
İnformasiya texnologiyaları | 302.8 | 302.8
İnformasiya texnologiyaları (tədris ingilis dilində) | 316.4 | 316.4
İnformasiya təhlükəsizliyi | 280.3 | 334.1
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 253.4 | 326.7
Kompüter mühəndisliyi | 299.1 | 299.1
Kompüter mühəndisliyi (tədris ingilis dilində) | 310.7 | 310.7

@Bakı Biznes Universiteti
İnformasiya texnologiyaları | 289.3 | 289.3
İnformasiya təhlükəsizliyi | 278 | 339.2

@Bakı Dövlət Universiteti (Rus bölməsi)
Fizika müəllimliyi (tədris ingilis dilində) | 366.4 | 366.4
İnformatika (rəqəmsal bacarıqlar) müəllimliyi | 324.7 | 324.7
Riyaziyyat müəllimliyi (tədris ingilis dilində) | 577 | 577
Fizika (tədris ingilis dilində) | 250 | 284.9
Kompüter elmləri | 363.2 | 363.2
Kompüter elmləri (tədris ingilis dilində) | 502 | 502
Riyaziyyat (tədris ingilis dilində) | 467.4 | 467.4
İnformasiya təhlükəsizliyi | 379.3 | 379.3
Kimya mühəndisliyi (tədris ingilis dilində) | 407.8 | 439.9

@Azərbaycan Dövlət Neft və Sənaye Universiteti (Rus bölməsi)
Fizika (tədris ingilis dilində) | 250 | 260.5
Kompüter elmləri | 384.5 | 384.5
Kompüter elmləri (tədris ingilis dilində) | 564.5 | 564.5
Riyaziyyat (tədris ingilis dilində) | 364.2 | 364.2
Cihaz mühəndisliyi | 276.9 | 276.9
Cihaz mühəndisliyi (tədris ingilis dilində) | 315.3 | 315.3
Data analitikası (tədris ingilis dilində) | 516.2 | 516.2
Ekologiya mühəndisliyi | 247.8 | 249.2
Ekologiya mühəndisliyi (tədris ingilis dilində) | 275.6 | 279
Elektrik və elektronika mühəndisliyi | 328.9 | 328.9
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 426 | 426
Energetika mühəndisliyi | 366.1 | 366.1
Energetika mühəndisliyi (tədris ingilis dilində) | 385 | 385
Geologiya və geofizika mühəndisliyi | 250.1 | 250.1
Geologiya və geofizika mühəndisliyi (tədris ingilis dilində) | 246.4 | 246.4
Həyat fəaliyyətinin təhlükəsizliyi mühəndisliyi | 256.1 | 256.1
İnformasiya texnologiyaları | 330.1 | 330.1
İnformasiya texnologiyaları (tədris ingilis dilində) | 540.7 | 540.7
İnformasiya təhlükəsizliyi | 492 | 492
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 574.3 | 574.3
Kimya mühəndisliyi | 423 | 439.2
Kimya mühəndisliyi (tədris ingilis dilində) | 561.4 | 561.4
Kompüter mühəndisliyi | 352.5 | 352.5
Kompüter mühəndisliyi (tədris ingilis dilində) | 506.3 | 506.3
Qida mühəndisliyi | 344.5 | 344.5
Qida mühəndisliyi (tədris ingilis dilində) | 381.9 | 381.9
Logistika və nəqliyyat texnologiyaları mühəndisliyi | 315.8 | 315.8
Logistika və nəqliyyat texnologiyaları mühəndisliyi (tədris ingilis dilində) | 379 | 379
Maşın mühəndisliyi (tədris ingilis dilində) | 200 | 256
Materiallar mühəndisliyi (tədris ingilis dilində) | 200 | 257.5
Mexanika mühəndisliyi | 261.5 | 261.5
Mexanika mühəndisliyi (tədris ingilis dilində) | 311.3 | 311.3
Mexatronika və robototexnika mühəndisliyi | 333.4 | 347.4
Mexatronika və robototexnika mühəndisliyi (tədris ingilis dilində) | 396.5 | 396.5
Mədən mühəndisliyi | 200 | 210.2
Mədən mühəndisliyi — subbakalavrlar üzrə | 87.8 | 87.8
Mədən mühəndisliyi (tədris ingilis dilində) | 200 | 318.8
Neft-qaz mühəndisliyi | 407.2 | 407.2
Neft-qaz mühəndisliyi (tədris ingilis dilində) | 505.4 | 505.4
Proseslərin avtomatlaşdırılması mühəndisliyi | 348.6 | 348.6
Proseslərin avtomatlaşdırılması mühəndisliyi (tədris ingilis dilində) | 414.5 | 414.5
Radiotexnika və telekommunikasiya mühəndisliyi | 258.3 | 258.3
Radiotexnika və telekommunikasiya mühəndisliyi (tədris ingilis dilində) | 277.6 | 277.6
Sənaye mühəndisliyi | 321.6 | 321.6
Sənaye mühəndisliyi (tədris ingilis dilində) | 432.1 | 432.1

@Azərbaycan Texniki Universiteti (Rus bölməsi)
Kompüter elmləri (tədris ingilis dilində) | 505.2 | 505.2
Data analitikası (tədris ingilis dilində) | 351.5 | 496.2
Elektrik və elektronika mühəndisliyi | 289.2 | 289.2
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 321.5 | 321.5
Energetika mühəndisliyi | 256.9 | 256.9
İnformasiya texnologiyaları | 410.5 | 410.5
İnformasiya texnologiyaları (tədris ingilis dilində) | 515 | 515
İnformasiya təhlükəsizliyi | 437.7 | 437.7
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 534.2 | 534.2
Kimya mühəndisliyi (tədris ingilis dilində) | 200 | 446
Kompüter mühəndisliyi | 379.7 | 379.7
Kompüter mühəndisliyi (tədris ingilis dilində) | - | 509.4
Kompüter mühəndisliyi (tədris ingilis dilində) | 468.8 | 468.8
Logistika və nəqliyyat texnologiyaları mühəndisliyi | 277.8 | 277.8
Mexatronika və robototexnika mühəndisliyi (tədris ingilis dilində) | 351.4 | 351.4
Proseslərin avtomatlaşdırılması mühəndisliyi | 347.5 | 347.5
Proseslərin avtomatlaşdırılması mühəndisliyi (tədris ingilis dilində) | 357.6 | 357.6
Radiotexnika və telekommunikasiya mühəndisliyi | 244.1 | 244.4
Radiotexnika və telekommunikasiya mühəndisliyi (tədris ingilis dilində) | 272.3 | 275.2

@Azərbaycan Memarlıq və İnşaat Universiteti (Rus bölməsi)
Ekologiya mühəndisliyi | 252.1 | 263.6
Ekologiya mühəndisliyi (tədris ingilis dilində) | 260.5 | 272.7
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 300.1 | 300.1
İnformasiya texnologiyaları | 351 | 351
İnformasiya texnologiyaları (tədris ingilis dilində) | 423.4 | 423.4
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 456.2 | 456.2
İnşaat mühəndisliyi | 328.6 | 328.6
İnşaat mühəndisliyi (tədris ingilis dilində) | 370.8 | 370.8
İnşaat mühəndisliyi (tədris ingilis dilində) | 377.9 | 377.9
Kommunikasiya sistemləri mühəndisliyi (tədris ingilis dilində) | 200 | 270
Meliorasiya mühəndisliyi | 245.6 | 250.1
Şəhərsalma | 278.5 | 278.5
Memarlıq | 318.2 | 318.2
Memarlıq (tədris ingilis dilində) | 361 | 361

@Azərbaycan Dövlət Pedaqoji Universiteti (Rus bölməsi)
Fizika müəllimliyi (tədris ingilis dilində) | 200 | 300.4
İnformatika (rəqəmsal bacarıqlar) müəllimliyi (tədris ingilis dilində) | 320.9 | 320.9
Riyaziyyat müəllimliyi (tədris ingilis dilində) | 200 | 414.5
Riyaziyyat və informatika (rəqəmsal bacarıqlar) müəllimliyi | 308.4 | 308.4
Texnologiya müəllimliyi | 222.2 | 226.2

@Azərbaycan Dövlət İqtisad Universiteti (Rus bölməsi)
Kompüter elmləri | 460.7 | 460.7
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 428.4 | 428.4
İnformasiya texnologiyaları | 434.1 | 434.1
İnformasiya texnologiyaları (tədris ingilis dilində) | 625.9 | 625.9
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 635.1 | 635.1
Kompüter mühəndisliyi (tədris ingilis dilində) | 615.9 | 615.9
Qida mühəndisliyi | 339 | 339

@Bakı Mühəndislik Universiteti (Rus bölməsi)
Fizika (tədris ingilis dilində) | 250 | 257.3
Kompüter elmləri (tədris ingilis dilində) | 488.7 | 488.7
Kompüter elmləri (tədris ingilis dilində) | 527 | 527
Riyaziyyat (tədris ingilis dilində) | 329.5 | 329.5
Data analitikası (tədris ingilis dilində) | 361.5 | 501.5
Ekologiya mühəndisliyi (tədris ingilis dilində) | 228.9 | 258.2
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 316.9 | 316.9
İnformasiya texnologiyaları (tədris ingilis dilində) | 467.5 | 467.5
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 553.6 | 553.6
İnşaat mühəndisliyi (tədris ingilis dilində) | 200 | 226.5
Kimya mühəndisliyi (tədris ingilis dilində) | 485.7 | 485.7
Kompüter mühəndisliyi (tədris ingilis dilində) | 493.4 | 493.4
Logistika və nəqliyyat texnologiyaları mühəndisliyi (tədris ingilis dilində) | 284.5 | 285.7
Mexanika mühəndisliyi (tədris ingilis dilində) | 267.4 | 267.4
Mexanika mühəndisliyi (tədris ingilis dilində) | 239.7 | 289.3
Memarlıq (tədris ingilis dilində) | 290 | 290
Proseslərin avtomatlaşdırılması mühəndisliyi (tədris ingilis dilində) | 360.9 | 360.9
Sənaye mühəndisliyi (tədris ingilis dilində) | 237.6 | 291.4

@Azərbaycan Respublikası Prezidenti yanında Dövlət İdarəçilik Akademiyası (Rus bölməsi)
Kompüter elmləri | 401.5 | 401.5

@ADA Universiteti (Rus bölməsi)
Kompüter elmləri (tədris ingilis dilində) | - | 697.5
Kompüter elmləri (tədris ingilis dilində) | 590.6 | -
Riyaziyyat (tədris ingilis dilində) | - | 621.9
Riyaziyyat (tədris ingilis dilində) | 422 | -
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 538.1 | -
İnformasiya texnologiyaları (tədris ingilis dilində) | - | 662.1
İnformasiya texnologiyaları (tədris ingilis dilində) | 400 | -
Kənd təsərrüfatı texnologiyaları (tədris ingilis dilində) | 390.1 | -
Kompüter mühəndisliyi (tədris ingilis dilində) | - | 656.2
Kompüter mühəndisliyi (tədris ingilis dilində) | 463.6 | -
Qida texnologiyaları (tədris ingilis dilində) | 412.5 | -
Memarlıq (tədris ingilis dilində) | 514.1 | -
Şəhərsalma (tədris ingilis dilində) | 400 | -
Heyvandarlıq (tədris ingilis dilində) | 400 | -
Heyvandarlıq (tədris ingilis dilində) — subbakalavrlar üzrə | 91 | -
Heyvandarlıq (tədris ingilis dilində) | 300 | -

@Azərbaycan Dövlət Rəssamlıq Akademiyası (Rus bölməsi)
Memarlıq (tədris Azərbaycan dilində) | 200 | 281.4
Memarlıq (tədris Azərbaycan dilində) — subbakalavrlar üzrə | 88.4 | -

@Milli Aviasiya Akademiyası (Rus bölməsi)
Aerokosmik mühəndislik | 347.1 | 347.1
Aerokosmik mühəndislik (tədris ingilis dilində) | 418.8 | 418.8
Aviasiya təhlükəsizliyi mühəndisliyi (tədris ingilis dilində) | 392.8 | 392.8
Cihaz mühəndisliyi (tədris ingilis dilində) | 332 | 332
Ekologiya mühəndisliyi (tədris ingilis dilində) | 249.8 | 252.8
Elektrik və elektronika mühəndisliyi | 292.9 | 292.9
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 309.3 | 316.4
Hava nəqliyyatının hərəkətinin təşkili mühəndisliyi (tədris ingilis dilində) | - | 430.7
Hava nəqliyyatının hərəkətinin təşkili mühəndisliyi (tədris ingilis dilində) | 400 | -
İnformasiya texnologiyaları (tədris ingilis dilində) | 449.9 | 449.9
Kompüter mühəndisliyi (tədris ingilis dilində) | 394.5 | 394.5
Logistika və nəqliyyat texnologiyaları mühəndisliyi | 320.3 | 320.3
Logistika və nəqliyyat texnologiyaları mühəndisliyi (tədris ingilis dilində) | 398 | 398
Mexanika mühəndisliyi (tədris ingilis dilində) | 283.2 | 290.3
Mexatronika və robototexnika mühəndisliyi | 319.5 | 357.2
Mexatronika və robototexnika mühəndisliyi (tədris ingilis dilində) | 360.4 | 360.4
Mühəndislik fizikası | 200 | 241.7
Radiotexnika və telekommunikasiya mühəndisliyi (tədris Azərbaycan dilində) | 271.3 | 271.3
Uçuş mühəndisliyi (tədris ingilis dilində) | - | 528
Uçuş mühəndisliyi (tədris ingilis dilində) | 400 | -

@Azərbaycan Dövlət Dəniz Akademiyası (Rus bölməsi)
Dəniz naviqasiyası mühəndisliyi (tədris ingilis dilində) | 389.2 | 389.2
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 150 | 305.3
Gəmi energetik qurğularının istismarı mühəndisliyi (tədris ingilis dilində) | 200 | 296.8

@Bakı Ali Neft Məktəbi (Rus bölməsi)
Kompüter elmləri (tədris ingilis dilində) | - | 674.1
Kompüter elmləri (tədris ingilis dilində) | 601.1 | -
Data analitikası (tədris ingilis dilində) | - | 652.1
Data analitikası (tədris ingilis dilində) | 400 | -
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | - | 675.9
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 642.9 | -
Kimya mühəndisliyi (tədris ingilis dilində) | - | 669.7
Kimya mühəndisliyi (tədris ingilis dilində) | 581.9 | -
Kompüter mühəndisliyi (tədris ingilis dilində) | - | 658.7
Kompüter mühəndisliyi (tədris ingilis dilində) | 400 | -
Neft-qaz mühəndisliyi (tədris ingilis dilində) | - | 643.2
Neft-qaz mühəndisliyi (tədris ingilis dilində) | 546.8 | -
Proseslərin avtomatlaşdırılması mühəndisliyi (tədris ingilis dilində) | - | 635.2
Proseslərin avtomatlaşdırılması mühəndisliyi (tədris ingilis dilində) | 453 | -

@Dövlət Gömrük Komitəsinin Akademiyası (Rus bölməsi)
İnformasiya texnologiyaları (tədris ingilis dilində) | 446.2 | 446.2

@Türkiyə-Azərbaycan Universiteti (Rus bölməsi)
Kompüter mühəndisliyi (tədris ingilis dilində) | - | 578.8
Qida mühəndisliyi (tədris ingilis dilində) | - | 401.7
Sənaye mühəndisliyi (tədris ingilis dilində) | - | 507.1

@Naxçıvan Dövlət Universiteti (Rus bölməsi)
Riyaziyyat müəllimliyi (tədris ingilis dilində) | 200 | 501.1
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 428.9 | 428.9
Kompüter mühəndisliyi (tədris ingilis dilində) | 296.5 | 296.5
Kompüter mühəndisliyi (tədris ingilis dilində) | 309.6 | 309.6

@Azərbaycan Dövlət Aqrar Universiteti (Gəncə şəhəri) (Rus bölməsi)
Aqromühəndislik | - | 213.2
İnformasiya texnologiyaları (tədris Azərbaycan dilində) | 281.3 | 281.3
Qida mühəndisliyi (tədris Azərbaycan dilində) | 252.4 | 279
Şərabçılıq | - | 167.3
Aqronomluq | - | 195.3
Aqronomluq (tədris ingilis dilində) | - | 179.6
Torpaqşünaslıq və aqrokimya | - | 196.8
Torpaqşünaslıq və aqrokimya (tədris ingilis dilində) | - | 163.2
Zoomühəndislik | - | 160.4

@Azərbaycan Texnologiya Universiteti (Gəncə şəhəri) (Rus bölməsi)
Ekologiya mühəndisliyi | 177 | -
Həyat fəaliyyətinin təhlükəsizliyi mühəndisliyi | 200 | 242.8
Həyat fəaliyyətinin təhlükəsizliyi mühəndisliyi — subbakalavrlar üzrə | 75.5 | 75.5
Kompüter mühəndisliyi | 250.4 | 270.6
Qida mühəndisliyi | 214.3 | 308.5
Şərabçılıq | 150 | 156.4
Şərabçılıq — subbakalavrlar üzrə | 51 | -
Şərabçılıq (tədris ingilis dilində) | 150 | 167.4

@Sumqayıt Dövlət Universiteti (Rus bölməsi)
Riyaziyyat müəllimliyi (tədris ingilis dilində) | 200 | 480.4

@Mingəçevir Dövlət Universiteti (Rus bölməsi)
Kompüter elmləri (tədris ingilis dilində) | 250 | 296.5
Kompüter elmləri (tədris ingilis dilində) — subbakalavrlar üzrə | 91.6 | -

@Qarabağ Universiteti (Rus bölməsi)
Riyaziyyat (tədris ingilis dilində) | - | 400.7
Data analitikası (tədris ingilis dilində) | - | 449.5
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 450 | -
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | - | 502.8
İnşaat mühəndisliyi (tədris ingilis dilində) | 450 | -
Kimya mühəndisliyi (tədris ingilis dilində) | 522.9 | -
Kompüter mühəndisliyi (tədris ingilis dilində) | - | 419.9
Mexanika mühəndisliyi (tədris ingilis dilində) | 450 | -

@"Azərbaycan" Universiteti (Rus bölməsi)
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 302.2 | 326.7

@Qərbi Kaspi Universiteti (Rus bölməsi)
Kompüter elmləri (tədris ingilis dilində) | 328.5 | 328.5
İnformasiya texnologiyaları (tədris ingilis dilində) | 317 | 317
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 280.6 | 329.8
Kompüter mühəndisliyi (tədris ingilis dilində) | 312.7 | 312.7
Mexatronika və robototexnika mühəndisliyi (tədris alman dilində) | 239.2 | 348.8

@Xəzər Universiteti (Rus bölməsi)
Fizika müəllimliyi | 200 | 311.2
Fizika müəllimliyi (tədris ingilis dilində) | 346.7 | 346.7
Riyaziyyat və informatika (rəqəmsal bacarıqlar) müəllimliyi (tədris Azərbaycan dilində) | 330.3 | 330.3
Kompüter elmləri (tədris ingilis dilində) | 421.3 | 421.3
Elektrik və elektronika mühəndisliyi (tədris ingilis dilində) | 239.4 | 258
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 472.7 | 472.7
İnşaat mühəndisliyi (tədris ingilis dilində) | 200 | 252
İnşaat mühəndisliyi (tədris ingilis dilində) — subbakalavrlar üzrə | 86.5 | 86.5
Kimya mühəndisliyi (tədris ingilis dilində) | 200 | 436.5
Kimya mühəndisliyi (tədris ingilis dilində) — subbakalavrlar üzrə | 51 | -
Kompüter mühəndisliyi (tədris ingilis dilində) | 359.2 | 359.2
Mexanika mühəndisliyi (tədris ingilis dilində) | 221.5 | 232.6
Memarlıq | 200 | 281.6
Memarlıq — subbakalavrlar üzrə | 83.6 | -
Memarlıq (tədris ingilis dilində) | 200 | 280
Memarlıq (tədris ingilis dilində) — subbakalavrlar üzrə | 78.3 | -
Neft-qaz mühəndisliyi (tədris ingilis dilində) | 200 | 390.5
Neft-qaz mühəndisliyi (tədris ingilis dilində) — subbakalavrlar üzrə | 77.8 | -
Radiotexnika və telekommunikasiya mühəndisliyi (tədris ingilis dilində) | 223.5 | 269.3

@"Odlar Yurdu" Universiteti (Rus bölməsi)
Riyaziyyat və informatika (rəqəmsal bacarıqlar) müəllimliyi (tədris ingilis dilində) | 272.1 | 272.1
İnformasiya texnologiyaları | 302.8 | 302.8
İnformasiya texnologiyaları (tədris ingilis dilində) | 316.4 | 316.4
İnformasiya təhlükəsizliyi | 280.3 | 334.1
İnformasiya təhlükəsizliyi (tədris ingilis dilində) | 253.4 | 326.7
Kompüter mühəndisliyi | 299.1 | 299.1
Kompüter mühəndisliyi (tədris ingilis dilində) | 310.7 | 310.7
"""

def read(n):
    return open(os.path.join(HERE, n), encoding="utf-8").read()

def write(n, t):
    open(os.path.join(HERE, n), "w", encoding="utf-8").write(t)

html, js, css = read("index.html"), read("script.js"), read("style.css")

# ---- 1) index.html: [ri|2026] bölməsini əvəz et
start = html.index("[ri|2026]")
end = html.index("\n[", start)          # növbəti [qrup|il] başlığı
if "@Bakı Dövlət Universiteti" in html[start:end]:
    sys.exit("index.html artıq yenilənib (ri|2026 doludur). Heç nə dəyişdirilmədi.")
new_html = html[:start] + "[ri|2026]\n\n" + BLOCK.strip("\n") + "\n" + html[end:]

# ---- 2) script.js: dərəcələr
m_start = js.index("const SAFE_MARGIN")
m_end = js.index("/* =========================================================\n   İXTİSAS SEÇİMİ\n", m_start)
NEW_JS = r"""const MAJOR_TIERS = [
    {
        className: "tier-risky",
        title: "Riskli",
        note: "Balın keçid balından 5 baldan az çoxdur.",
        min: 0,
        max: 5
    },
    {
        className: "tier-fit",
        title: "Ən Uyğun",
        note: "Balın keçid balından 5–20 bal çoxdur.",
        min: 5,
        max: 20
    },
    {
        className: "tier-high",
        title: "Yüksək Ehtimal",
        note: "Balın keçid balından 20–50 bal çoxdur.",
        min: 20,
        max: 50
    },
    {
        className: "tier-top",
        title: "Ən Yüksək Ehtimal",
        note: "Balın keçid balından 50 baldan çox çoxdur.",
        min: 50,
        max: Infinity
    }
];


function renderEligibleRecords(eligibleRecords, userScore) {

    const items = eligibleRecords.map((record) => {

        const stateScore = parseScore(record.stateScore);
        const paidScore = parseScore(record.paidScore);

        const stateEligible =
            stateScore !== null && userScore >= stateScore;

        const paidEligible =
            paidScore !== null && userScore >= paidScore;

        /*
         * Dövlət sifarişi keçirsə ona görə, yoxsa ödənişliyə görə.
         */
        const threshold =
            stateEligible ? stateScore : paidScore;

        return {
            record,
            stateScore,
            paidScore,
            stateEligible,
            paidEligible,
            threshold,
            margin: userScore - threshold
        };
    });

    items.sort((a, b) => b.threshold - a.threshold);

    return MAJOR_TIERS.map((tier) => {

        const tierItems = items.filter((item) => {
            return item.margin >= tier.min && item.margin < tier.max;
        });

        return renderMajorTier(tier, tierItems);

    }).join("");
}


function renderMajorTier(tier, items) {

    if (items.length === 0) return "";

    let html = `
        <div class="major-tier ${tier.className}">

            <h3 class="major-tier-title">
                ${escapeHTML(tier.title)} (${items.length})
            </h3>

            <p class="major-tier-note">
                ${escapeHTML(tier.note)}
            </p>
    `;

    items.forEach((item) => {

        const { record } = item;

        html += `
            <div class="major-result-specialty">

                <div class="major-result-specialty-name">
                    ${escapeHTML(record.specialty)}
                    <small class="major-result-uni">
                        ${escapeHTML(record.university)}
                    </small>
                </div>

                <div class="major-result-scores">
        `;

        if (item.stateScore !== null) {
            html += `
                <span class="major-score state">
                    Dövlət sifarişi:
                    ${escapeHTML(record.stateScore)}
                    ${item.stateEligible ? "✓" : ""}
                </span>
            `;
        } else {
            html += `
                <span class="major-score unavailable">
                    Dövlət sifarişi: -
                </span>
            `;
        }

        if (item.paidScore !== null) {
            html += `
                <span class="major-score paid">
                    Ödənişli:
                    ${escapeHTML(record.paidScore)}
                    ${item.paidEligible ? "✓" : ""}
                </span>
            `;
        } else {
            html += `
                <span class="major-score unavailable">
                    Ödənişli: -
                </span>
            `;
        }

        html += `
                    <span class="major-margin">
                        Fərq: +${item.margin.toFixed(2)}
                    </span>

                </div>

            </div>
        `;
    });

    html += `
        </div>
    `;

    return html;
}


"""
new_js = js[:m_start] + NEW_JS + js[m_end:]

# ---- 3) style.css
CSS = """

/* İxtisas seçimi — ehtimal dərəcələri */

.major-tier.tier-risky .major-tier-title { color: #c0392b; }
.major-tier.tier-fit .major-tier-title { color: #0c67bd; }
.major-tier.tier-high .major-tier-title { color: #1b7f3b; }
.major-tier.tier-top .major-tier-title { color: #0f5e2a; }
"""
new_css = css.rstrip("\n") + "\n" + CSS

# ---- yedək + yazma
bk = os.path.join(HERE, "backup_before_ri2026")
os.makedirs(bk, exist_ok=True)
for n in ("index.html", "script.js", "style.css"):
    shutil.copy2(os.path.join(HERE, n), os.path.join(bk, n))
write("index.html", new_html)
write("script.js", new_js)
write("style.css", new_css)
print("Hazırdır. Yedək: backup_before_ri2026/")
