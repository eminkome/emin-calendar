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
    1: {"content": "Aralık ayına hoş geldin Damla! Bu takvimi sırf her gün yüzünde ufak bir tebessüm olsun diye hazırladım. İlk günün sürprizi: İyi ki varsın.", "icon": "❤️", "effect": "heart-beat"},
    2: {"content": "Bugün hava ne kadar soğuk olursa olsun, aklıma geldiğinde içim ısınıyor. Kendine çok iyi bak bugün.", "icon": "🔥", "effect": "fire-flicker"},
    3: {"content": "Bazen tek bir mesajın bile bütün günümün modunu değiştirmeye yetiyor. Haberın olsun istedim.", "icon": "✨", "effect": "star-spin"},
    4: {"content": "Bugün kendine sıcak bir kahve (ya da çay) ısmarla, benden olsun. Bir dahaki sefere karşılıklı içeriz.", "icon": "☕", "effect": "steam-rise"},
    5: {"content": "Seninle konuşurken zamanın nasıl geçtiğini gerçekten anlamıyorum. En sevdiğim zaman kaybı sensin.", "icon": "🚀", "effect": "rocket-fly"},
    6: {"content": "Gülüşün gerçekten çok güzel Damla. Bugün ne olursa olsun o gülüşü solduracak hiçbir şeye izin verme.", "icon": "💛", "effect": "heart-beat"},
    7: {"content": "Haftanın yorgunluğu üstündeyse derin bir nefes al. Her şeyin üstesinden gelecek kadar güçlüsün, ben sana hep güveniyorum.", "icon": "💡", "effect": "idea-flash"},
    8: {"content": "Bugünün hatırlatması: Dünyada milyarlarca insan var ama benim en çok merak ettiğim 'bugün günün nasıl geçti?' cevabı hep seninki.", "icon": "💬", "effect": "typing-bounce"},
    9: {"content": "Küçük bir itiraf: Bazen hiçbir şey yapmazken bile aklıma gelip duruyorsun, fena halde alıştım sana.", "icon": "❤️", "effect": "heart-beat"},
    10: {"content": "Yılın son ayındayız ama benim için bu yılın en güzel detaylarından biri kesinlikle seninle olan anlarımız.", "icon": "🎉", "effect": "party-pop"},
    11: {"content": "Yıldızlara bakmayı sever misin bilmem ama benim gözümde ortamın bütün ışığını sen topluyorsun.", "icon": "⭐", "effect": "star-spin"},
    12: {"content": "Takvimin yarısına geldik bile! Umarım buraya kadar her kutuda biraz olsun mutlu olmuşsundur Damla.", "icon": "🎊", "effect": "party-pop"},
    13: {"content": "Bugün biraz şımarma hakkın var. Canın ne istiyorsa onu yap, ben her türlü arkandayım.", "icon": "🔥", "effect": "fire-flicker"},
    14: {"content": "Seninle ilgili en sevdiğim şeylerden biri de bu kadar doğal ve samimi olman. Yanında kendim gibi olabilmek çok güzel.", "icon": "❤️", "effect": "heart-beat"},
    15: {"content": "Eğer bugün canını sıkan bir şey olduysa hemen bana yaz, beraber dağıtırız. Biliyorsun, buradayım.", "icon": "💬", "effect": "typing-bounce"},
    16: {"content": "Kış mevsimini sevmek için bir sürü sebep var ama en güzeli seninle geçecek olması.", "icon": "☕", "effect": "steam-rise"},
    17: {"content": "Bazen kelimeler yetmiyor ama kısaca özetlemek gerekirse: Hayatıma çok güzel bir renk kattın Damla.", "icon": "✨", "effect": "star-spin"},
    18: {"content": "Bugün aynaya bakıp kendine bir iltifat et. Etmezsen ben ederim, çünkü fazlasıyla hak ediyorsun.", "icon": "💡", "effect": "idea-flash"},
    19: {"content": "Seninle yapacağımız daha çok plan, gideceğimiz çok yer var. Hepsi için şimdiden heyecanlıyım.", "icon": "🚀", "effect": "rocket-fly"},
    20: {"content": "Sadece şunu bilmeni istedim; ne zaman ihtiyacın olursa, saat kaç olursa olsun bir telefon uzağındayım.", "icon": "❤️", "effect": "heart-beat"},
    21: {"content": "En uzun geceye geldik. Gece ne kadar uzun olursa olsun, aklımda hep senin sıcaklığın var.", "icon": "🔥", "effect": "fire-flicker"},
    22: {"content": "Yeni yıla çok az kaldı. Dilek listemin en başında senin hep mutlu ve huzurlu olman var.", "icon": "⭐", "effect": "star-spin"},
    23: {"content": "Yarın son kutu! Bu küçük takvim biter ama sana olan hislerim ve ilgim hiç bitmeyecek, emin olabilirsin.", "icon": "🎉", "effect": "party-pop"},
    24: {"content": "Son kutuya geldik Damla! 24 gün boyunca her kutuda benden bir parça vardı. Yeni yılda da her günümde senin olman dileğiyle... İyi ki hayatımdasın, seni çok seviyorum. ❤️", "icon": "❤️", "effect": "heart-beat"},
}

@app.get("/reward/{day}")
async def get_reward(day: int):
    return REWARDS.get(
        day,
        {"content": "Senin için her gün ayrı özel Damla.", "icon": "❤️", "effect": "heart-beat"}
    )
