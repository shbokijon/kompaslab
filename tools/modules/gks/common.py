# Umumiy manba havolalari (GKS M1–M5). Faqat rasmiy sahifalar (2026-11-28: gksscholarship.com, esteri.it, JoongAng Daily olib tashlandi).
def a(url, text):
    return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'

U27 = a("https://www.mofa.go.kr/ca-en/brd/m_5231/view.do?seq=761813", "2027 GKS-U e'loni va yo'riqnomasi (Koreya TIV sayti, 10.09.2026)")
G26 = a("https://www.mofa.go.kr/gr-en/brd/m_6940/view.do?seq=761664", "2026 GKS-G e'loni va yo'riqnomasi (Koreya TIV sayti, 03.02.2026)")
SIK = a("https://www.studyinkorea.go.kr", "Study in Korea (NIIED rasmiy portali)")
APO = a("https://gov.uz/oz/advice/72/document/2620", "gov.uz: rasmiy hujjatlarga apostil qo'yish")
TOPIK = a("https://www.topik.go.kr", "TOPIK rasmiy sayti")

STD = f"{U27}; {G26}; {SIK}. Faktlar 31.10.2026 holatiga; har sikl yangi yo'riqnoma bilan qayta tekshiring. Koreyscha va inglizcha matn farq qilsa, koreyscha versiya ustun."
