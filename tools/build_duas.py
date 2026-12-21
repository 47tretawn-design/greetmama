"""Builds /ramadan-duas/. The Arabic comes from tools/duas_arabic.json, copied by script from published Qur'an and hadith files and compared across copies (21 Dec 2026). Never retype it by hand."""
import re,html,json,os,sys
sys.path.insert(0,'tools');import build_eid as B
from duas_cards import C,AR
e=html.escape;U='https://greetmama.com/ramadan-duas/';X={c[0]:c for c in C}
T='Dua for Breaking Fast (Iftar) and 7 More Ramadan Duas | GreetMama'
D='The dua for breaking your fast at iftar in Arabic, with how to say it, its meaning and its source. Plus duas for Laylat al-Qadr, your host, your parents and more.'
def b(k,h):
    _,t,w,s,m,src=X[k];return f'<section class="dua" id="{k}"><h2>{e(h)}</h2><p class="when">{e(w)}</p><p class="arb" lang="ar" dir="rtl">{AR[k]}</p><p class="say"><b>Say:</b> {e(s)}</p><p><b>Meaning:</b> {e(m)}</p><p class="disc">Source: {e(src)}</p></section>'
FAQ=[('What is the dua for breaking the fast?','A well-known one is “'+X['breakfast'][3]+'”. It means: “'+X['breakfast'][4]+'” It is reported in Sunan Abi Dawud 2357 and graded hasan (good) by Al-Albani.'),
('When do you say the dua for iftar?','The words “the thirst has gone” suit the moment just after you have had water or dates. Many people also make their own du’a just before sunset. Customs differ, so follow what your teacher or family has learned.'),
('What about “Allahumma laka sumtu”?','Many families say this one, which means “O Allah, for You I have fasted”. It is reported in Sunan Abi Dawud 2358. Al-Albani and other hadith scholars graded that report weak (daif), so this page puts the other one first. Ask a scholar you trust if you are unsure.'),
('What is the dua for Laylat al-Qadr?','“'+X['qadr'][3]+'”. It means: “'+X['qadr'][4]+'” Some reports add the word “kareem”, which means generous.'),
('Can I make dua in English?','Many Muslims make personal du’a in their own language. For du’a inside the formal prayer, views differ, so ask a scholar you trust.')]
O=[('breakfast','Dua for breaking the fast at iftar'),('host','Dua for the person who gave you iftar'),('after','Dua after eating'),('qadr','Dua for Laylat al-Qadr'),('parents','Dua for your parents'),('family','Dua for your family'),('ease','Dua before something hard'),('both','Dua for this life and the next')]
M='<main><h1>The dua for breaking your fast, and 7 more for Ramadan</h1><p>Here is each du’a in Arabic, with how to say it, what it means and where it comes from.</p><p>'+' · '.join(f'<a href="#{k}">{e(h.replace("Dua ","").replace("for ","",1).capitalize() if k!="qadr" else "Laylat al-Qadr")}</a>' for k,h in O)+'</p>'
for i,(k,h) in enumerate(O):
    M+=b(k,h)
    if i==3: M+='<div class="card promo"><h3>Keep them by the table</h3><p>Our printable pack has 16 du’a cards, two wall sheets and blank cards for your own. £2.99 + VAT (£3.59 in the UK) from our own Etsy shop.</p><p><a class="btn" href="https://www.etsy.com/listing/@@LID@@" target="_blank" rel="noopener">See the du’a cards on Etsy →</a></p></div>'
M+='<h2>How to say them</h2><p>The English letters are only a guide. <b>aa</b>, <b>ee</b> and <b>oo</b> are long sounds, <b>dh</b> is the sound at the start of “this”, and <b>‘</b> comes from deep in the throat. Listening to someone who reads Arabic will help the most.</p><h2>Common questions</h2>'+''.join(f'<h3>{e(q)}</h3><p>{e(a)}</p>' for q,a in FAQ)
M+='<h2>Where the words come from</h2><p>The Arabic was copied from published texts of the Qur’an and the hadith collections, and each du’a was compared with other copies. The meanings are in plain English and are not a formal translation. No scholar has reviewed this page. If you spot a mistake or are unsure, please ask an imam or teacher you trust.</p><h2>More for Ramadan</h2><p><a href="/suhoor-iftar-ideas/">Suhoor and iftar ideas</a> · <a href="/ramadan-pregnancy/">Fasting while pregnant or breastfeeding</a> · <a href="/ramadan-eid-baby-names/">Ramadan and Eid baby names</a> · <a href="/eid-gifts/">Eid gifts</a></p></main>'
def build(lid):
    s=open('ramadan-eid-new-mums/index.html').read()
    s=re.sub(r'<title>.*?(?=<link rel="preconnect")',lambda _:f'<title>{e(T)}</title><meta name="description" content="{e(D)}"><link rel="canonical" href="{U}"><meta property="og:title" content="{e(T)}"><meta property="og:description" content="{e(D)}"><meta property="og:url" content="{U}"><meta property="og:type" content="article"><meta property="og:image" content="https://greetmama.com/pins/dua-for-breaking-fast.jpg">\n',s,count=1,flags=re.S)
    s=re.sub(r'<style>.*?</style>','',s,flags=re.S)
    ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},ensure_ascii=False)
    css="<style>.dua{padding:6px 0 14px;border-bottom:1px solid #e5e0d8;max-width:720px;scroll-margin-top:110px}.dua h2{margin-bottom:0}.when{margin-top:2px;color:#4b5563}.arb{font-family:'Amiri',serif;font-size:clamp(1.9rem,6.4vw,2.6rem);line-height:1.95;color:var(--em);margin:10px 0;text-align:right}.say{font-size:1.1rem}.promo{max-width:720px;margin:26px 0}</style>"
    s=s.replace('</head>',css+'<script type="application/ld+json">'+ld+'</script></head>',1);s=re.sub(r'<main>.*?</main>',lambda _:M.replace('@@LID@@',str(lid)),s,flags=re.S)
    os.makedirs('ramadan-duas',exist_ok=True);open('ramadan-duas/index.html','w').write(s)
if __name__=='__main__': build(sys.argv[1])
