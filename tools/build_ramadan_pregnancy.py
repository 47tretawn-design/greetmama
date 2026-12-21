"""Builds /ramadan-pregnancy/. Health facts come only from the pages in SRC (read 21 Dec 2026). Recheck them before changing advice."""
import re,html,json,os
e=html.escape;U='https://greetmama.com/ramadan-pregnancy/'
T='Fasting in Ramadan While Pregnant or Breastfeeding (2027) | GreetMama'
D='Do you have to fast in Ramadan if you are pregnant or breastfeeding? What to ask your midwife, when to break your fast, suhoor and iftar ideas, and missed fasts.'
SRC=[('Tommy’s: Ramadan and pregnancy','https://www.tommys.org/pregnancy-information/about-us/tommys-midwives-blog/ramadan-and-pregnancy-should-i-be-fasting'),('British Nutrition Foundation: Ramadan and pregnancy','https://www.nutrition.org.uk/nutrition-for/pregnancy/ramadan-and-pregnancy'),('The Breastfeeding Network: breastfeeding during Ramadan','https://www.breastfeedingnetwork.org.uk/breastfeeding-during-ramadan/')]
FAQ=[('Do I have to fast if I am pregnant?','Islamic law allows pregnant and breastfeeding women not to fast if they fear it could harm them or their baby. Speak to your midwife or GP about your health, and to a scholar you trust about the ruling.'),
('Is it safe to fast while pregnant?','The evidence is not clear-cut. Some studies link fasting to slightly lower birth weights and others find no difference. It depends on your health and your stage of pregnancy, so have a check with your midwife or GP before you decide.'),
('How do I make up fasts I miss?','Missed fasts can be made up later. If that is not possible, many people pay fidyah, which provides food for someone in need for each day missed. Scholars differ on which applies to you, so ask one you trust.'),
('Can I fast if I am breastfeeding?','You are not required to. The Breastfeeding Network advises strongly against fasting while your baby is under six months and fed only on breast milk. Speak to your GP or health visitor first.'),
('Do blood tests or vaccines break the fast?','Tommy’s says that blood tests, injections and vaccines do not break the fast, so there is no need to put off an appointment. If you are unsure, ask your scholar.')]

def ul(*x): return '<ul>'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
M=f'''<main><h1>Fasting in Ramadan while pregnant or breastfeeding</h1>
<p>You do not have to fast if you fear it could harm you or your baby. If you would like to, talk to your midwife or GP first. Ramadan 2027 is expected to begin around 8 February, so now is a good time to book that chat.</p>
<div class="note" style="border-left-color:#b91c1c;background:#fef2f2"><b>Stop fasting and get help</b>{ul('<b>Your baby is moving less than usual, or the pattern has changed:</b> call your maternity unit straight away, day or night. Do not wait for iftar.','<b>You feel dizzy, faint, weak or confused, or tired even after resting:</b> break your fast with a sweet drink and something salty, or a rehydration drink, and contact your midwife or doctor.','<b>You have bleeding, strong pain, a bad headache that will not go, or your waters break:</b> call your maternity unit straight away.')}In an emergency in the UK, call 999.</div>
<h2>Before you decide</h2><p>Your midwife or GP can check your health and talk through what fasting could mean for you. Ask them about:</p>
{ul('Any condition you have, especially diabetes (including gestational diabetes), anaemia or a thyroid problem. Tommy’s lists these as reasons not to fast.','How far along you are. The last three months need extra care because your body needs more energy.','Medicines you take during the day. Do not stop or move them without asking.','Whether fasting on some days only would suit you better.')}
<p>Researchers do not agree on how fasting affects a pregnancy. Some studies found slightly lower birth weights, and others found no difference. A doctor who knows your history can tell you more than a general answer can.</p>
<h2>If you are not fasting</h2><p>You can still have a full Ramadan. Read or listen to Qur’an, make du’a, give charity, share iftar with your family, or help to pack food for neighbours. Rest counts too.</p>
<p>Missed fasts can be made up later. If you cannot do that, fidyah provides food for someone in need for each day missed. Scholars differ on which applies in pregnancy and breastfeeding, so ask one you trust.</p>
<h2>If you and your midwife agree that you can fast</h2><div class="grid">
<div class="card"><h3>At suhoor</h3>{ul('Do not skip it.','Choose food that releases energy slowly: oats, wholemeal bread, beans or wholewheat pasta.','Add protein, such as well-cooked eggs, beans or yoghurt.','Go easy on salty food, which makes you thirsty.')}</div>
<div class="card"><h3>At iftar</h3>{ul('Start with water and dates.','Soups, stews, fruit and vegetables help to put fluid back.','Keep fried and very sugary food small.','Limit caffeine in tea, coffee and cola.')}</div>
<div class="card"><h3>Through the day</h3>{ul('Rest when you can and avoid heavy lifting.','Notice your baby’s movements every day.','Check your urine. Dark urine, or passing very little, is an early sign of dehydration.','Keep taking folic acid and vitamin D as advised, outside fasting hours.')}</div></div>
<p>Between iftar and suhoor, spread your drinks out rather than having them all at once. If you have gestational diabetes and your doctor has agreed a plan, follow that plan and not this list.</p>
<h2>If you are breastfeeding</h2>
{ul('While your baby is under six months and has only breast milk, the Breastfeeding Network strongly advises against fasting.','Feed as often as you normally would. Swapping feeds for bottles can lower your supply.','Severe dehydration can lower your supply, so drink well after iftar and stop fasting if you feel unwell.','Call your midwife, health visitor or GP if your baby has fewer wet nappies than usual, is very sleepy or is not feeding well. For urgent advice in the UK, call 111.')}
<h2>Common questions</h2>{''.join(f'<h3>{e(q)}</h3><p>{e(a)}</p>' for q,a in FAQ)}
<h2>Where this comes from</h2><p>The advice on fasting is based on these pages, read on 21 December 2026:</p>{ul(*[f'<a href="{u}" target="_blank" rel="noopener">{e(n)}</a>' for n,u in SRC])}
<p class="disc">This page is general information. It is not medical advice or a religious ruling, and it has not been reviewed by a doctor or scholar. Your own midwife, GP and scholar come first.</p>
<h2>More for Ramadan and Eid</h2><p><a href="/suhoor-iftar-ideas/">Suhoor and iftar ideas</a> · <a href="/ramadan-duas/">Ramadan duas</a> · <a href="/ramadan-eid-new-mums/">Ramadan and Eid for new mums</a> · <a href="/eid-gifts/">Eid gifts</a> · <a href="/due-date-calculator/">Hijri due date calculator</a></p></main>'''
s=open('ramadan-eid-new-mums/index.html').read()
s=re.sub(r'<title>.*?(?=<link rel="preconnect")',lambda _:f'<title>{e(T)}</title><meta name="description" content="{e(D)}"><link rel="canonical" href="{U}"><meta property="og:title" content="{e(T)}"><meta property="og:description" content="{e(D)}"><meta property="og:url" content="{U}"><meta property="og:type" content="article">\n',s,count=1,flags=re.S)
s=re.sub(r'<style>.*?</style>','',s,flags=re.S)
ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},ensure_ascii=False)
s=s.replace('</head>','<style>main li{margin:6px 0}main .card ul{padding-left:20px}</style><script type="application/ld+json">'+ld+'</script></head>',1)
s=re.sub(r'<main>.*?</main>',lambda _:M,s,flags=re.S);os.makedirs('ramadan-pregnancy',exist_ok=True);open('ramadan-pregnancy/index.html','w').write(s)
def ed(f,a,b):
    s=open(f).read()
    if 'ramadan-pregnancy/' in s: return
    assert a in s,(f,a);open(f,'w').write(s.replace(a,b,1))
ed('ramadan-eid-new-mums/index.html',"<h2>Baby's first Ramadan",'<p><a class="btn" href="/ramadan-pregnancy/">Fasting while pregnant or breastfeeding: read the guide</a></p>\n<h2>Baby\'s first Ramadan')
ed('index.html','<div class="card"><a class="cover" href="/eid-gifts/">','<div class="card"><a class="cover" href="/ramadan-pregnancy/"><h3>Ramadan in pregnancy</h3><p>Whether to fast, what to ask your midwife, and when to stop.</p></a></div><div class="card"><a class="cover" href="/eid-gifts/">')
ed('links/index.html','<p><a class="btn" style="display:block;text-align:center" href="/eid-gifts/">','<p><a class="btn" style="display:block;text-align:center" href="/ramadan-pregnancy/">Ramadan while pregnant or breastfeeding</a></p><p><a class="btn" style="display:block;text-align:center" href="/eid-gifts/">')
ed('halal-postpartum-wellness/index.html','</main>','<p>Thinking about fasting? Read <a href="/ramadan-pregnancy/">Ramadan while pregnant or breastfeeding</a>.</p></main>')
s=open('sitemap.xml').read()
if U not in s: open('sitemap.xml','w').write(s.replace('</urlset>',f'<url><loc>{U}</loc><lastmod>2026-12-21</lastmod></url></urlset>'))
