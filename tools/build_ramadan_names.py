"""Builds /ramadan-eid-baby-names/. Meanings are the plain Arabic sense; most were seen on Behind the Name, MadeForMums, Fatherly or KFUPM on 21 Dec 2026. Check any new name before adding it."""
import re,html,json,os,sys
sys.path.insert(0,'tools')
import build_eid as B
e=html.escape;U='https://greetmama.com/ramadan-eid-baby-names/'
g=dict(b='Boy',g='Girl',u='Boy or girl')
L=[('moon','Moon, stars and light','Ramadan begins and ends with the new moon.',[
('Hilal','هلال','b','Crescent moon; used for girls in Turkey'),('Badr','بدر','b','Full moon; also the battle fought in Ramadan'),('Qamar','قمر','u','Moon'),('Mahnoor','ماه نور','g','Moonlight (Persian and Urdu)'),('Najm','نجم','b','Star'),('Najma','نجمة','g','Star'),('Thurayya','ثريا','g','The Pleiades star cluster; also spelled Soraya'),('Tariq','طارق','b','Night visitor; morning star'),('Layla','ليلى','g','Night'),('Sahar','سحر','g','The time just before dawn'),('Fajr','فجر','g','Dawn'),('Duha','ضحى','g','Morning; the name of a surah'),('Noor','نور','u','Light'),('Anwar','أنور','b','Brighter; more luminous'),('Munir','منير','b','Shining; giving light'),('Munira','منيرة','g','Shining; giving light'),('Siraj','سراج','b','Lamp'),('Misbah','مصباح','u','Lamp'),('Diya','ضياء','u','Light; glow')]),
('ramadan','Ramadan, prayer and patience','Names for the things the month is about.',[
('Ramadan','رمضان','b','The holy month itself'),('Rayyan','ريان','b','Quenched; a gate of Paradise for those who fast has this name'),('Sabir','صابر','b','Patient'),('Sabira','صابرة','g','Patient'),('Karim','كريم','b','Generous'),('Karima','كريمة','g','Generous'),('Iman','إيمان','g','Faith'),('Huda','هدى','g','Guidance'),('Furqan','فرقان','b','Telling right from wrong; a name for the Qur’an'),('Ayah','آية','g','Sign; verse of the Qur’an'),('Dua','دعاء','g','Prayer; supplication'),('Sajid','ساجد','b','One who bows down in prayer'),('Sajida','ساجدة','g','One who bows down in prayer'),('Abid','عابد','b','Worshipper'),('Abida','عابدة','g','Worshipper'),('Salih','صالح','b','Good; righteous; the name of a prophet'),('Saliha','صالحة','g','Good; righteous'),('Shakir','شاكر','b','Thankful'),('Shakira','شاكرة','g','Thankful'),('Rahma','رحمة','g','Mercy'),('Sakina','سكينة','g','Calm; peace of heart'),('Ihsan','إحسان','u','Doing good; kindness'),('Zakiyya','زكية','g','Pure')]),
('eid','Eid, joy and good news','For a baby who arrives with the celebrations.',[
('Eid','عيد','b','Festival'),('Farah','فرح','g','Joy'),('Farhan','فرحان','b','Happy'),('Bushra','بشرى','g','Good news'),('Bashir','بشير','b','Bringer of good news'),('Basma','بسمة','g','Smile'),('Basim','باسم','b','Smiling'),('Bassam','بسام','b','One who smiles often'),('Said','سعيد','b','Happy; fortunate'),('Saida','سعيدة','g','Happy; fortunate'),('Saad','سعد','b','Good fortune'),('Hana','هناء','g','Happiness; contentment'),('Yusra','يسرى','g','Ease'),('Naim','نعيم','b','Comfort; bliss'),('Mubarak','مبارك','b','Blessed, as in Eid Mubarak'),('Baraka','بركة','g','Blessing'),('Hiba','هبة','g','Gift'),('Atiya','عطية','u','Gift')]),
('adha','For Eid al-Adha','Names from the story of Prophet Ibrahim and his family.',[
('Ibrahim','إبراهيم','b','The prophet at the heart of Eid al-Adha'),('Ismail','إسماعيل','b','Son of Ibrahim'),('Hajar','هاجر','g','Mother of Ismail')])]
N=sum(len(x[3]) for x in L);names=[n for x in L for n in x[3]];assert len({n[0] for n in names})==N
T=f'{N} Ramadan & Eid Baby Names with Meanings, for Boys & Girls | GreetMama'
D=f'{N} Ramadan and Eid baby names for boys and girls, with Arabic script and meanings: moon and light, prayer and patience, joy and good news, and Eid al-Adha.'
FAQ=[('Can I call my baby Ramadan or Eid?','Both are used as names, mostly for boys. If you would like something softer, Hilal means crescent moon and Farah means joy.'),
('Which baby name means Ramadan moon?','Hilal is the Arabic word for the crescent moon, which marks the start and end of Ramadan. Badr means full moon and Qamar means moon.'),
('Which names mean blessing or gift?','Mubarak means blessed and Baraka means blessing. Hiba and Atiya both mean gift.'),
('When will Ramadan and Eid be in 2027?','Ramadan is expected to begin around 8 February and Eid al-Fitr is expected on 9 or 10 March, depending on the moon. Eid al-Adha is expected around 16 May.')]
def li(n):
    slug=n[0].lower();nm=e(n[0]);nm=f'<a href="/baby-names/{slug}/">{nm}</a>' if os.path.exists(f'baby-names/{slug}/index.html') else nm
    return f'<div class="nm" data-g="{n[2]}"><b>{nm}</b><span class="ar" lang="ar" dir="rtl">{n[1]}</span><span class="mean">{e(n[3])}</span><span class="sx">{g[n[2]]}</span></div>'
M=f'<main><h1>{N} Ramadan and Eid baby names, with meanings</h1><p>Expecting a baby around Ramadan or Eid? These names come from the moon, the prayers and the joy of the season. Each one has its Arabic spelling and meaning.</p><div class="pickg" role="group" aria-label="Show names for"><button class="btn alt" data-f="a" aria-pressed="true">All</button><button class="btn" data-f="b" aria-pressed="false">Boys</button><button class="btn" data-f="g" aria-pressed="false">Girls</button></div>'
for k,h,p,x in L: M+=f'<section><h2 id="{k}">{e(h)}</h2><p>{e(p)}</p><div class="names">'+''.join(map(li,x))+'</div></section>'
wa='Which Ramadan or Eid baby name do you like best? '+U
import urllib.parse as Q
M+=f'<p><a class="btn alt" href="https://wa.me/?text={Q.quote(wa)}" target="_blank" rel="noopener">Ask your family on WhatsApp</a></p><h2>When you have chosen</h2><p>Put the name on a card or a keepsake. These are from our own Etsy shop.</p><div class="grid">'+''.join(B.card(i,'en') for i in (4645357757,4636041410,4640012304))+'</div><p><a href="/eid-gifts/">See all our Eid gifts</a></p><h2>Common questions</h2>'+''.join(f'<h3>{e(q)}</h3><p>{e(a)}</p>' for q,a in FAQ)
M+='<h2>More names</h2><p><a href="/baby-names/">Search all our Muslim baby names</a> · <a href="/due-date-calculator/">Find your Hijri due date</a> · <a href="/ramadan-pregnancy/">Ramadan while pregnant or breastfeeding</a></p><p class="disc">Meanings are given as commonly understood and can vary by language and family. If a name matters to you for religious reasons, ask a scholar you trust.</p></main>'
CSS=B.CSS+'<style>.names{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:0 28px}.nm{display:grid;grid-template-columns:1fr auto;gap:0 12px;padding:12px 0;border-bottom:1px solid #e5e0d8;align-items:baseline}.nm b{font-size:1.15rem;color:var(--em)}.nm .ar{text-align:right;line-height:1.3}.nm .sx{font-size:.85rem;color:#6b7280;text-align:right}.nm[hidden],section[hidden]{display:none}.pickg button{border:0;cursor:pointer;font-family:inherit;font-size:1rem}.pickg button:focus-visible{outline:3px solid var(--em);outline-offset:2px}</style>'
JS="<script>document.querySelectorAll('.pickg button').forEach(b=>b.onclick=()=>{const f=b.dataset.f;document.querySelectorAll('.pickg button').forEach(x=>{const on=x===b;x.setAttribute('aria-pressed',on);x.classList.toggle('alt',on)});document.querySelectorAll('.nm').forEach(n=>n.hidden=f!='a'&&n.dataset.g!=f&&n.dataset.g!='u')})</script>"
if __name__=='__main__':
    s=open('ramadan-eid-new-mums/index.html').read()
    s=re.sub(r'<title>.*?(?=<link rel="preconnect")',lambda _:f'<title>{e(T)}</title><meta name="description" content="{e(D)}"><link rel="canonical" href="{U}"><meta property="og:title" content="{e(T)}"><meta property="og:description" content="{e(D)}"><meta property="og:url" content="{U}"><meta property="og:type" content="article"><meta property="og:image" content="https://greetmama.com/pins/ramadan-eid-baby-names.jpg">\n',s,count=1,flags=re.S)
    s=re.sub(r'<style>.*?</style>','',s,flags=re.S)
    ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},ensure_ascii=False)
    s=s.replace('</head>',CSS+'<script type="application/ld+json">'+ld+'</script></head>',1);s=re.sub(r'<main>.*?</main>',lambda _:M,s,flags=re.S).replace('</body>',JS+'</body>')
    os.makedirs('ramadan-eid-baby-names',exist_ok=True);open('ramadan-eid-baby-names/index.html','w').write(s)
    def ed(f,a,b):
        s=open(f).read()
        if 'ramadan-eid-baby-names/' in s: return
        assert a in s,(f,a);open(f,'w').write(s.replace(a,b,1))
    ed('index.html','<div class="card"><a class="cover" href="/ramadan-pregnancy/">','<div class="card"><a class="cover" href="/ramadan-eid-baby-names/"><h3>Ramadan and Eid baby names</h3><p>Names from the moon, the prayers and the joy of the season.</p></a></div><div class="card"><a class="cover" href="/ramadan-pregnancy/">')
    ed('links/index.html','<p><a class="btn" style="display:block;text-align:center" href="/ramadan-pregnancy/">','<p><a class="btn" style="display:block;text-align:center" href="/ramadan-eid-baby-names/">Ramadan and Eid baby names</a></p><p><a class="btn" style="display:block;text-align:center" href="/ramadan-pregnancy/">')
    ed('ramadan-eid-new-mums/index.html','<h2>Eid gifts from our shop</h2>','<p>Still choosing a name? See our <a href="/ramadan-eid-baby-names/">Ramadan and Eid baby names</a>.</p>\n<h2>Eid gifts from our shop</h2>')
    s=open('baby-names/index.html').read()
    if 'ramadan-eid-baby-names/' not in s:
        i=s.index('</p>',s.index('</h1>'))+4;open('baby-names/index.html','w').write(s[:i]+f'<p><a href="/ramadan-eid-baby-names/">Baby due around Ramadan or Eid? See {N} names for the season</a></p>'+s[i:])
    s=open('sitemap.xml').read()
    if U not in s: open('sitemap.xml','w').write(s.replace('</urlset>',f'<url><loc>{U}</loc><lastmod>2026-12-21</lastmod></url></urlset>'))
    print(N)
