# Text-Based RPG Game

Tamamen kendi bildiklerimle birlikte, python ile geliştirdiğim turn-based RPG oyunu. Tek oyunculu veya iki oyunculu modda Boss'a karşı savaşabilirsiniz.

## Özellikler
- **Tek oyunculu mod**: Oyuncu vs Boss
- **İki oyunculu mod**: 2 oyuncu birlikte Boss'a karşı savaşıyor
- **Silah sistemi**: 4 farklı silah, her birinin kendine özgü özellikleri
  - Mızrak, Ağır Kılıç, Hafif Kılıç, Yay
- **Combat mekanikler**:
  - Normal vuruş + Kritik vuruş sistemi
  - Kritik hit şansı silaha göre değişiyor (45%-75%)
  - Savunma sistemi (hasar azaltma)
  - Boss'un rastgele hedef seçmesi (2 oyuncu modunda)

## Teknolojiler
- Python 3.x
- OOP konseptleri (Dictionary-based state management)
- Random module (kritik hit, hedef seçimi)

## Nasıl Oynanır
```bash
python main_tr.py
```
1. Oyuncu sayısını seçin
2. İsim girin
3. Random silah alacaksınız
4. ENTER'a basarak saldırın
5. Boss'u yenmek = Kazanma!
