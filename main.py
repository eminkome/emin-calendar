from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

REWARDS = {
    1: {"content": "Aralık ayına hoş geldin! Bu ayın kuralı basit: Ertelediğin her şeyi 'Ocak'ta hallederim' demeden önce bir kez daha düşün.", "icon": "🚀", "effect": "rocket-fly"},
    2: {"content": "Kahve içmeden uyanamıyorsan sorun sende değil, yerçekiminde. Bir fincan al, bugün harika işler çıkaracaksın.", "icon": "☕", "effect": "steam-rise"},
    3: {"content": "Hatırlatma: En karmaşık problemler bile küçük adımlarla çözülür. Tabii önce telefonunu elinden bırakabilirsen.", "icon": "💡", "effect": "idea-flash"},
    4: {"content": "Bugün kendine 'ben bu işi hallederim' de. Beynin buna inanmaya başladığında gerçekten hallediyorsun, bilimsel olarak (neredeyse) kanıtlandı.", "icon": "🔥", "effect": "fire-flicker"},
    5: {"content": "Eğer bugün her şey ters gidiyorsa, bil ki evren seni karakter gelişimi bölümüne almıştır. Pes etmek yok!", "icon": "⭐", "effect": "star-spin"},
    6: {"content": "Küçük bir mola vermek tembellik değildir, şarj olmaktır. Ama o molayı 4 saatlik reels maratonuna çevirme lütfen.", "icon": "💬", "effect": "typing-bounce"},
    7: {"content": "Haftanın yorgunluğu üstündeyse derin bir nefes al. Şimdiye kadar zorlandığın her günü atlattın, bugünü de tereyağından kıl çeker gibi geçersin.", "icon": "❤️", "effect": "heart-beat"},
    8: {"content": "Mükemmel olmayı bekleme, başlamak zaten işin yarısı. Diğer yarısı da 'bir şekilde halledeceğiz' özgüveni.", "icon": "🚀", "effect": "rocket-fly"},
    9: {"content": "Bugün modun düşükse sevdiğin bir şarkıyı aç. Bilimsel araştırmalar gösteriyor ki iyi bir şarkı + kahve = yenilmezlik.", "icon": "🎉", "effect": "party-pop"},
    10: {"content": "Kış geldi, hava soğuk ama senin enerjin ortamı ısıtmaya yeter. Yataktan çıkmayı başardıysan bugünün ilk zaferini aldın sayılır.", "icon": "🔥", "effect": "fire-flicker"},
    11: {"content": "Bazen en iyi fikirler duşta ya da tam uyuyacakken gelir. Bugün o fikirlerden biri kapını çalacak, hazır ol!", "icon": "💡", "effect": "idea-flash"},
    12: {"content": "Takvimin yarısına geldik bile! Yılın son düzlüğünde tempoyu bozma, bitiş çizgisi göründü.", "icon": "🎊", "effect": "party-pop"},
    13: {"content": "Bugün biraz şımarma hakkın var. Kendine küçük bir ödül ver, hak ettin. (Bütçeyi patlatmadan tabii.)", "icon": "☕", "effect": "steam-rise"},
    14: {"content": "Başkalarının hızıyla kendi yolunu kıyaslama. Kaplumbağa da yarışı kazanmıştı, üstelik hiç stres yapmadan.", "icon": "⭐", "effect": "star-spin"},
    15: {"content": "Bugün birine sebepsiz yere güzel bir şey söyle. Hem onun günü güzelleşsin hem de karma puanın artsın.", "icon": "❤️", "effect": "heart-beat"},
    16: {"content": "Hata yapmaktan korkma; hata yapmayan tek kişi hiçbir şey denemeyen kişidir. Dene, boz, düzelt, devam et!", "icon": "🚀", "effect": "rocket-fly"},
    17: {"content": "Üşengeçlik canavarı bugün kapını çalarsa 'evde yokum' de. Sadece 10 dakika odaklan, gerisi zaten akıp gelecek.", "icon": "🔥", "effect": "fire-flicker"},
    18: {"content": "Aynaya bak ve gülümse. Evet biraz klişe ama cidden işe yarıyor, bedava dopamin sonuçta.", "icon": "✨", "effect": "star-spin"},
    19: {"content": "Planların her zaman tıkır tıkır işlemeyebilir. B planı, C planı boşuna icat edilmedi; esnek ol, yoluna devam et.", "icon": "💡", "effect": "idea-flash"},
    20: {"content": "Bugün su içmeyi unutma! Kaktüs değilsin, arada bir kendini sulaman lazım.", "icon": "💬", "effect": "typing-bounce"},
    21: {"content": "En uzun geceye geldik. Gece ne kadar uzun olursa olsun sabah yine gelecek, o yüzden dertleri büyütmeye gerek yok.", "icon": "🔥", "effect": "fire-flicker"},
    22: {"content": "Yeni yıla sayılı günler kaldı. 'Yeni yıl, yeni ben' demeden önce eski senin de ne kadar yol katettiğini takdir et.", "icon": "⭐", "effect": "star-spin"},
    23: {"content": "Yarın son kutu! Bu yıl öğrendiğin her şey gelecek yılın süper gücü olacak. Hazırlan!", "icon": "🎉", "effect": "party-pop"},
    24: {"content": "Son kutuya ulaştın! 24 gün boyunca buradaydın, emeğine ve enerjine sağlık. Yeni yıl sana bol kahkaha, sıfır stres ve harika sürprizler getirsin! 🎄", "icon": "🎉", "effect": "party-pop"},
}

@app.get("/reward/{day}")
async def get_reward(day: int):
    return REWARDS.get(
        day,
        {"content": "Takvimde böyle bir gün yok ama senin enerjin sınır tanımıyor, harikasın!", "icon": "✨", "effect": "star-spin"}
    )
