import json
AR=json.load(open('tools/duas_arabic.json'))
# key: title, when, say, meaning, source
C=[
('breakfast','Breaking your fast','At iftar, once you have broken your fast','Dhahabadh-dhama’u wabtallatil-‘urooq, wa thabatal-ajru in shaa’ Allah','The thirst has gone, the veins are refreshed and the reward is certain, if Allah wills.','Sunan Abi Dawud 2357'),
('host','For the person who fed you','After iftar at someone’s home','Aftara ‘indakumus-saa’imoon, wa akala ta‘aamakumul-abraar, wa sallat ‘alaykumul-malaa’ikah','May people who are fasting break their fast with you, may good people eat your food, and may the angels pray for you.','Sunan Abi Dawud 3854'),
('after','After eating','When you finish a meal','Alhamdu lillaahil-ladhee at‘amanee haadhaa wa razaqaneehi min ghayri hawlin minnee wa laa quwwah','All praise is for Allah, who fed me this and gave it to me without any power or strength of my own.','Jami‘ at-Tirmidhi 3458'),
('forgot','If you forgot Bismillah','When you remember in the middle of a meal','Bismillaahi awwalahu wa aakhirah','In the name of Allah, at its beginning and at its end.','Sunan Abi Dawud 3767'),
('qadr','Laylat al-Qadr','On the last nights of Ramadan','Allaahumma innaka ‘afuwwun tuhibbul-‘afwa fa‘fu ‘annee','O Allah, You are the Pardoner and You love to pardon, so pardon me.','Sunan Ibn Majah 3850'),
('sleep','Before you sleep','When you get into bed','Bismikal-laahumma amootu wa ahyaa','In Your name, O Allah, I die and I live.','Sahih al-Bukhari 6324'),
('wake','When you wake up','First thing, or at suhoor','Alhamdu lillaahil-ladhee ahyaanaa ba‘da maa amaatanaa wa ilayhin-nushoor','All praise is for Allah, who gave us life after He made us die, and to Him we will be raised.','Sahih al-Bukhari 6312'),
('both','For this life and the next','At any time','Rabbanaa aatinaa fid-dunyaa hasanah, wa fil-aakhirati hasanah, wa qinaa ‘adhaaban-naar','Our Lord, give us good in this world and good in the next, and keep us safe from the punishment of the Fire.','Qur’an 2:201'),
('knowledge','For learning','Before school, homework or reading','Rabbi zidnee ‘ilmaa','My Lord, give me more knowledge.','Qur’an 20:114'),
('ease','Before something hard','Before a test, a talk or a new start','Rabbish-rah lee sadree, wa yassir lee amree','My Lord, open up my heart, and make my task easy for me.','Qur’an 20:25–26'),
('parents','For your parents','At any time','Rabbirhamhumaa kamaa rabbayaanee sagheeraa','My Lord, have mercy on them, as they raised me when I was small.','Qur’an 17:24'),
('family','For your family','At any time','Rabbanaa hab lanaa min azwaajinaa wa dhurriyyaatinaa qurrata a‘yun, waj‘alnaa lil-muttaqeena imaamaa','Our Lord, let our wives, husbands and children be a joy to our eyes, and make us a good example for people who are mindful of You.','Qur’an 25:74'),
('child','Hoping for a child','At any time','Rabbi hab lee mil-ladunka dhurriyyatan tayyibah, innaka samee‘ud-du‘aa’','My Lord, give me good children from You. You hear every prayer.','Qur’an 3:38'),
('prayer','To keep up your prayers','At any time','Rabbij‘alnee muqeemas-salaati wa min dhurriyyatee, rabbanaa wa taqabbal du‘aa’','My Lord, make me someone who keeps up the prayer, and my children too. Our Lord, accept my prayer.','Qur’an 14:40'),
('thanks','For saying thank you','When something good happens','Rabbi awzi‘nee an ashkura ni‘matakal-latee an‘amta ‘alayya wa ‘alaa waalidayy','My Lord, help me to be thankful for the blessing You gave to me and to my parents.','From Qur’an 27:19'),
('accept','After a good deed','When you finish something good','Rabbanaa taqabbal minnaa, innaka antas-samee‘ul-‘aleem','Our Lord, accept this from us. You are the One who hears all and knows all.','Qur’an 2:127')]
assert {c[0] for c in C}==set(AR),(set(AR)^{c[0] for c in C})
