import re,html,json
I='https://i.etsystatic.com/69360999/r/il/'
# id: (price, digital, image, en, es, ar)
P={
4642175136:(17.99,0,'72242d/9101898563/il_570xN.9101898563_9mkk.jpg',"Eid gift sack with their name","Saco de regalos de Eid con su nombre","كيس هدايا العيد باسم طفلك"),
4640711960:(21.99,0,'1a0d4b/9043698068/il_570xN.9043698068_j7sk.jpg',"Kids’ Eid Mubarak T-shirt","Camiseta infantil Eid Mubarak","تيشيرت عيد مبارك للأطفال"),
4640886467:(3.99,1,'7e43cf/9092799313/il_570xN.9092799313_spz0.jpg',"Ramadan countdown with their name","Cuenta atrás de Ramadán con su nombre","تقويم رمضان باسم طفلك"),
4645782322:(3.99,1,'','Good deeds journal and activity book','Diario de buenas acciones de Ramadán (en inglés)','دفتر الأعمال الطيبة في رمضان (بالإنجليزية)'),
4645802101:(2.99,1,'','Ramadan du’a cards','Tarjetas de du’as de Ramadán (árabe e inglés)','بطاقات أدعية رمضان (بالعربية والإنجليزية)'),
4640012304:(16.99,0,'a7575a/9038664706/il_570xN.9038664706_1ha6.jpg',"Baby’s First Eid 2027 bodysuit","Body “Baby’s First Eid 2027”","بودي أول عيد للمولود 2027"),
4636041410:(13.99,0,'4e7d36/9057411237/il_570xN.9057411237_jy1g.jpg',"Eid ornament with their name","Adorno de Eid con su nombre","زينة العيد بالاسم"),
4645357757:(1.99,1,'40f4a7/9124929647/il_570xN.9124929647_el54.jpg',"Aqiqah card with baby’s name","Tarjeta de Aqiqa con el nombre del bebé","بطاقة عقيقة باسم المولود"),
4641623184:(24.99,0,'371a1e/9098044191/il_570xN.9098044191_5v8s.jpg',"Eid Mubarak cushion with name","Cojín Eid Mubarak con nombre","وسادة عيد مبارك بالاسم"),
4640712116:(19.99,0,'91412c/9091517355/il_570xN.9091517355_g0xi.jpg',"Eid Mubarak tote bag","Bolsa de tela Eid Mubarak","حقيبة قماش عيد مبارك"),
4631602149:(9.99,0,'59734e/8975675600/il_570xN.8975675600_gys8.jpg',"Eid mug with their name","Taza de Eid con su nombre","كوب العيد بالاسم"),
4631596315:(9.99,0,'0caccb/9023437935/il_570xN.9023437935_nosb.jpg',"Eid lantern mug","Taza de Eid con farolillo","كوب العيد بالفانوس"),
4635189946:(14.99,0,'bb872d/9003435026/il_570xN.9003435026_o9qr.jpg',"Ramadan mug with their name","Taza de Ramadán con su nombre","كوب رمضان بالاسم"),
4630117344:(1.99,1,'646e86/9054027754/il_570xN.9054027754_ep0h.jpg',"Eid card with their name","Tarjeta de Eid con su nombre","بطاقة العيد بالاسم"),
4630118606:(1.99,1,'f096eb/9054037798/il_570xN.9054037798_8v66.jpg',"Arabic Eid card with their name","Tarjeta de Eid en árabe con su nombre","بطاقة العيد بالعربية مع الاسم"),
4636036435:(1.99,1,'45baed/9057379783/il_570xN.9057379783_8uh4.jpg',"Urdu Eid card with their name","Tarjeta de Eid en urdu con su nombre","بطاقة العيد بالأردية مع الاسم"),
4636038308:(7.99,1,'71b1fc/9057387689/il_570xN.9057387689_pp49.jpg',"5 Eid and Ramadan cards with names","5 tarjetas de Eid y Ramadán con nombres","5 بطاقات عيد ورمضان بالأسماء"),
4631693627:(1.49,1,'184d50/9024196189/il_570xN.9024196189_ovc8.jpg',"Eid gift labels with names","Etiquetas de regalo de Eid con nombres","ملصقات هدايا العيد بالأسماء"),
4640011120:(2.99,1,'c25e3a/9038657272/il_570xN.9038657272_ntyg.jpg',"Ramadan and Eid decorations to print","Decoración de Ramadán y Eid para imprimir","زينة رمضان والعيد للطباعة")}
G=[('kids',[4642175136,4640711960,4640886467,4645782322]),('baby',[4640012304,4636041410,4645357757]),('mum',[4641623184,4640712116,4631602149,4631596315,4635189946]),('cards',[4630117344,4630118606,4636036435,4636038308,4631693627,4640011120,4645802101])]
T={
'en':dict(url='/eid-gifts/',dirn='ltr',title='Eid Gifts 2027: Personalised Presents for Kids, Baby & Mum | GreetMama',desc='Eid gift ideas for 2027, many with their name on: gift sacks, first Eid outfits, mugs, cushions, cards and labels, from £1.49. Eid al-Fitr is expected 9 or 10 March.',h1='Eid gifts for children, baby and mum',
 intro='Eid al-Fitr 2027 is expected on Tuesday 9 or Wednesday 10 March, depending on the moon. Here are presents for the children, for baby’s first Eid, and for the mum who makes it all happen.',
 when='When to order',whent='Printed gifts are made to order, so order by about 20 February to be safe. Cards, labels and other printables with a name are sent to your Etsy messages within 24 hours, so they work right up to the last few days of Ramadan. The good deeds journal downloads straight away.',
 g=dict(kids=('For children','A sack for their presents, something to wear, and two things to keep them busy in the month before.'),baby=('Baby’s first Eid','Keepsakes for the first one, and a card if you are celebrating an Aqiqah too.'),mum=('For mum, grandma and hosts','Easy presents to take with you when you visit.'),cards=('Cards, labels and decorations to print','Add names at home. Handy for a whole class or a big family.')),
 look='View on Etsy →',dig='£{p} + VAT (£{v} in the UK)',phys='£{p}',
 faqh='Eid gift questions',faq=[('When is Eid al-Fitr 2027?','It is expected on Tuesday 9 or Wednesday 10 March 2027. The exact day is confirmed when the new moon is sighted, and it can differ between countries and mosques.'),('What is Eidi?','Eidi is a gift, often money in an envelope, that older relatives give to children at Eid. Many families add a small present or a card with the child’s name.'),('Do people give presents at Eid al-Adha too?','Many families do. Eid al-Adha 2027 is expected around 16 May. Gifts that say Eid Mubarak suit both Eids.'),('What can I give a new mum at Eid?','Something for her as well as for baby: a mug or cushion with her name, a cooked meal, or an afternoon of childcare.')],
 more='More for Ramadan and Eid',ml=[('/ramadan-eid-new-mums/','Ramadan and Eid for new mums'),('/islamic-baby-gifts/','Aqeeqah and baby gifts'),('/baby-showers-around-the-world/','Baby showers around the world')],
 disc='The items on this page are from our own Etsy shop. Prices checked 21 December 2026; Etsy shows the final price in your currency.',hint='Send this list to family on WhatsApp',wa='Eid gift ideas: https://greetmama.com/eid-gifts/'),
'es':dict(url='/es/regalos-eid/',dirn='ltr',title='Regalos de Eid 2027 personalizados para niños, bebé y mamá | GreetMama',desc='Ideas de regalos de Eid 2027, muchos con su nombre: sacos de regalos, ropa del primer Eid, tazas, cojines, tarjetas y etiquetas. Eid al-Fitr se espera el 9 o 10 de marzo.',h1='Regalos de Eid para niños, bebé y mamá',
 intro='Se espera que Eid al-Fitr 2027 sea el martes 9 o el miércoles 10 de marzo, según la luna. Aquí tienes regalos para los niños, para el primer Eid del bebé y para mamá.',
 when='Cuándo pedir',whent='Los regalos impresos se hacen por encargo y se envían por correo: pídelos con tiempo, antes de principios de febrero si vives fuera del Reino Unido. Las tarjetas y etiquetas con nombre llegan a tus mensajes de Etsy en 24 horas para imprimir en casa. El diario de buenas acciones se descarga al momento.',
 g=dict(kids=('Para los niños','Un saco para sus regalos, algo que ponerse y una cuenta atrás para Ramadán.'),baby=('El primer Eid del bebé','Recuerdos del primer Eid y una tarjeta por si también celebráis la Aqiqa.'),mum=('Para mamá, la abuela y los anfitriones','Regalos fáciles de llevar cuando vas de visita.'),cards=('Tarjetas, etiquetas y decoración para imprimir','Añade los nombres e imprime en casa.')),
 look='Ver en Etsy →',dig='£{p} + impuestos',phys='£{p}',
 faqh='Preguntas sobre regalos de Eid',faq=[('¿Cuándo es Eid al-Fitr 2027?','Se espera el martes 9 o el miércoles 10 de marzo de 2027. El día exacto se confirma con el avistamiento de la luna nueva y puede variar según el país.'),('¿Qué es el Eidi?','Es un regalo, a menudo dinero en un sobre, que los mayores dan a los niños en Eid.'),('¿También se hacen regalos en Eid al-Adha?','Muchas familias sí. Eid al-Adha 2027 se espera alrededor del 16 de mayo.')],
 more='Más en GreetMama',ml=[('/es/nombres-arabes/','Nombres árabes para bebés'),('/es/calculadora-embarazo-hijri/','Calculadora de embarazo Hijri')],
 disc='Los artículos de esta página son de nuestra propia tienda de Etsy, con textos en inglés o árabe salvo que se indique. Precios revisados el 21 de diciembre de 2026; Etsy muestra el precio final en tu moneda.',hint='Enviar esta lista por WhatsApp',wa='Ideas de regalos de Eid: https://greetmama.com/es/regalos-eid/'),
'ar':dict(url='/ar/hadaya-al-eid/',dirn='rtl',title='هدايا العيد 2027 بالاسم للأطفال والمولود والأم | GreetMama',desc='أفكار هدايا عيد الفطر 2027، كثير منها بالاسم: أكياس هدايا، ملابس أول عيد، أكواب، وسائد، بطاقات وملصقات. من المتوقع أن يحل العيد في 9 أو 10 مارس.',h1='هدايا العيد للأطفال والمولود والأم',
 intro='من المتوقع أن يحل عيد الفطر 2027 يوم الثلاثاء 9 مارس أو الأربعاء 10 مارس، حسب رؤية الهلال. هنا هدايا للأطفال، ولأول عيد للمولود، وللأم.',
 when='متى تطلبين؟',whent='الهدايا المطبوعة تُصنع حسب الطلب وتُرسل بالبريد، فمن الأفضل طلبها مبكرًا، قبل بداية فبراير إذا كنتِ خارج المملكة المتحدة. أما البطاقات والملصقات بالاسم فتصلك في رسائل Etsy خلال 24 ساعة لتطبعيها في المنزل. أما دفتر الأعمال الطيبة فيمكن تنزيله فورًا.',
 g=dict(kids=('للأطفال','كيس لهداياهم، وملابس للعيد، وتقويم لشهر رمضان.'),baby=('أول عيد للمولود','تذكارات لأول عيد، وبطاقة إن كنتم تحتفلون بالعقيقة أيضًا.'),mum=('للأم والجدة وأهل البيت','هدايا سهلة تأخذينها معك في الزيارات.'),cards=('بطاقات وملصقات وزينة للطباعة','أضيفي الأسماء واطبعيها في المنزل.')),
 look='عرض على Etsy ←',dig='£{p} + الضريبة',phys='£{p}',
 faqh='أسئلة عن هدايا العيد',faq=[('متى عيد الفطر 2027؟','من المتوقع أن يكون يوم الثلاثاء 9 مارس أو الأربعاء 10 مارس 2027، ويتأكد اليوم برؤية الهلال، وقد يختلف من بلد إلى آخر.'),('ما هي العيدية؟','هدية يقدمها الكبار للأطفال في العيد، وغالبًا ما تكون نقودًا في ظرف.'),('هل تُقدَّم الهدايا في عيد الأضحى أيضًا؟','كثير من العائلات تفعل ذلك. من المتوقع أن يحل عيد الأضحى 2027 في حدود 16 مايو.')],
 more='المزيد على GreetMama',ml=[('/ar/asmaa-mawaleed/','أسماء مواليد إسلامية'),('/ar/hasibat-alwilada/','حاسبة موعد الولادة')],
 disc='المنتجات في هذه الصفحة من متجرنا على Etsy. روجعت الأسعار في 21 ديسمبر 2026، ويعرض Etsy السعر النهائي بعملتك.',hint='أرسلي القائمة عبر واتساب',wa='أفكار هدايا العيد: https://greetmama.com/ar/hadaya-al-eid/')}
import urllib.parse as U,os
e=html.escape
def card(i,l):
    p,d,im,*n=P[i];t=T[l];name=n[{'en':0,'es':1,'ar':2}[l]]
    pr=(t['dig'] if d else t['phys']).format(p=f'{p:.2f}',v=f'{p*1.2:.2f}')
    return f'<a class="card eid" href="https://www.etsy.com/listing/{i}" target="_blank" rel="noopener"><img src="/img/eid/{i}.webp" alt="{e(name)}" width="570" height="570" loading="lazy"><h3>{e(name)}</h3><p class="price"><bdi>{pr}</bdi></p><span class="btn">{t["look"]}</span></a>'
CSS='<style>.eid{padding:0 0 16px;overflow:hidden;text-decoration:none;color:inherit;display:flex;flex-direction:column}.eid img{width:100%;height:auto;aspect-ratio:1;object-fit:cover;display:block}.eid h3{font-size:1.05rem;margin:12px 16px 4px;text-wrap:balance}.eid .price{margin:0 16px 10px;font-weight:700}.eid .btn{margin:auto 16px 0;align-self:flex-start}.eid:focus-visible{outline:3px solid var(--gold);outline-offset:2px}.grid{grid-template-columns:repeat(auto-fill,minmax(210px,1fr))}@media(max-width:480px){.grid{grid-template-columns:1fr 1fr;gap:10px}.eid h3{font-size:.95rem;margin:10px 10px 4px}.eid .price{margin:0 10px 8px;font-size:.85rem}.eid .btn{margin:auto 10px 0;padding:8px 12px;font-size:.85rem}}</style>'
ALT=''.join(f'<link rel="alternate" hreflang="{k}" href="https://greetmama.com{v["url"]}">' for k,v in T.items())+'<link rel="alternate" hreflang="x-default" href="https://greetmama.com/eid-gifts/">'
def build(l,base):
    t=T[l];s=open(base).read();s=s[:s.index('<title>')]+s[s.index('<link rel="preconnect"'):]
    url='https://greetmama.com'+t['url'];og='https://greetmama.com/img/eid/og.jpg'
    ld=[{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in t['faq']]},{"@context":"https://schema.org","@type":"ItemList","name":t['h1'],"itemListElement":[{"@type":"ListItem","position":k+1,"url":f"https://www.etsy.com/listing/{i}"} for k,i in enumerate(sum((x for _,x in G),[]))]}]
    head=f'<title>{e(t["title"])}</title><meta name="description" content="{e(t["desc"])}"><link rel="canonical" href="{url}">{ALT}<meta property="og:title" content="{e(t["title"])}"><meta property="og:description" content="{e(t["desc"])}"><meta property="og:url" content="{url}"><meta property="og:type" content="article"><meta property="og:image" content="{og}">\n'
    s=s.replace('<link rel="preconnect"',head+'<link rel="preconnect"',1).replace('</head>',CSS+''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in ld)+'</head>',1)
    m=f'<main><h1>{e(t["h1"])}</h1><p>{e(t["intro"])}</p><div class="note"><b>{e(t["when"])}</b><br>{e(t["whent"])}</div>'
    for k,ids in G: m+=f'<h2 id="{k}">{e(t["g"][k][0])}</h2><p>{e(t["g"][k][1])}</p><div class="grid">'+''.join(card(i,l) for i in ids)+'</div>'
    m+=f'<p><a class="btn alt" href="https://wa.me/?text={U.quote(t["wa"])}" target="_blank" rel="noopener">{e(t["hint"])}</a></p><h2>{e(t["faqh"])}</h2>'+''.join(f'<h3>{e(q)}</h3><p>{e(a)}</p>' for q,a in t['faq'])
    m+=f'<h2>{e(t["more"])}</h2><p>'+' · '.join(f'<a href="{h}">{e(x)}</a>' for h,x in t['ml'])+f'</p><p class="disc">{e(t["disc"])}</p></main>'
    s=re.sub(r'<main>.*?</main>',lambda _:m,s,flags=re.S);d='.'+t['url'];os.makedirs(d,exist_ok=True);open(d+'index.html','w').write(s)
if __name__=='__main__':
    build('en','ramadan-eid-new-mums/index.html');build('es','es/index.html');build('ar','ar/index.html')
    # links from other pages
    def ed(f,a,b):
        s=open(f).read()
        if b in s or 'eid-gifts/"><h3>' in s and f=='index.html': return
        assert s.count(a)>=1,(f,a);open(f,'w').write(s.replace(a,b,1))
    css=CSS
    f='ramadan-eid-new-mums/index.html';s=open(f).read()
    if 'eid-gifts/' not in s:
        s=s.replace('</head>',css+'</head>',1).replace("<h2>Family finance",'<h2>Eid gifts from our shop</h2><div class="grid">'+''.join(card(i,'en') for i in (4642175136,4640012304,4640886467,4641623184))+'</div><p><a class="btn" href="/eid-gifts/">See all Eid gifts</a></p><p class="disc">These four are from our own Etsy shop.</p>\n<h2>Family finance',1);open(f,'w').write(s)
    f='islamic-baby-gifts/index.html';s=open(f).read()
    if 'eid-gifts/' not in s:
        s=s.replace('</head>',css+'</head>',1).replace('<p>New to these customs','<h2>Cards and first Eid keepsakes</h2><div class="grid">'+''.join(card(i,'en') for i in (4645357757,4640012304,4636041410))+'</div><p>These are from our own Etsy shop. <a href="/eid-gifts/">See all our Eid gifts</a>.</p><p>New to these customs',1);assert 'eid-gifts/' in s;open(f,'w').write(s)
    ed('index.html','<p>Outfits, décor and gentle tips for new mums in Ramadan.</p></a></div>','<p>Outfits, décor and gentle tips for new mums in Ramadan.</p></a></div><div class="card"><a class="cover" href="/eid-gifts/"><h3>Eid gifts</h3><p>Gift sacks, first Eid outfits, mugs, cushions and cards in English, Arabic and Urdu.</p></a></div>')
    ed('links/index.html','<p><a class="btn" style="display:block;text-align:center" href="/modest-maternity/">','<p><a class="btn" style="display:block;text-align:center" href="/eid-gifts/">Eid gifts</a></p><p><a class="btn" style="display:block;text-align:center" href="/modest-maternity/">')
    ed('es/index.html','<div class="card"><h3>Ropa de maternidad modesta','<div class="card"><h3>Regalos de Eid</h3><p>Sacos de regalos, tazas, cojines y tarjetas.</p><a class="btn" href="/es/regalos-eid/">Ver regalos de Eid</a></div>\n<div class="card"><h3>Ropa de maternidad modesta')
    s=open('ar/index.html').read()
    if 'hadaya-al-eid' not in s:
        a=s.index('<div class="card"><a class="cover" href="/ar/hasibat-alwilada/">');j=s.index('</a></div>',a)+10
        s=s[:j]+'\n<div class="card"><a class="cover" href="/ar/hadaya-al-eid/"><h3>هدايا العيد</h3><p>أكياس هدايا وأكواب ووسائد وبطاقات باسم من تحبين.</p></a></div>'+s[j:];open('ar/index.html','w').write(s)
    import glob
    n=0
    for f in glob.glob('**/*.html',recursive=True):
        s=open(f).read();o=s
        if '>Eid Gifts</a>' not in s: s=s.replace('<a href="/islamic-baby-gifts/">Gifts</a>','<a href="/islamic-baby-gifts/">Gifts</a><a href="/eid-gifts/">Eid Gifts</a>',1)
        if f.startswith('es/') and '>Regalos de Eid</a>' not in s: s=s.replace('<a href="/">English</a>','<a href="/es/regalos-eid/">Regalos de Eid</a><a href="/">English</a>',1)
        if f.startswith('ar/') and '>هدايا العيد</a>' not in s: s=s.replace('<a href="/">English</a>','<a href="/ar/hadaya-al-eid/">هدايا العيد</a><a href="/">English</a>',1)
        if s!=o: open(f,'w').write(s);n+=1
    print('nav',n)
    s=open('sitemap.xml').read()
    for t in T.values():
        u='https://greetmama.com'+t['url']
        if u not in s: s=s.replace('</urlset>',f'<url><loc>{u}</loc><lastmod>2026-12-21</lastmod></url></urlset>')
    open('sitemap.xml','w').write(s)
