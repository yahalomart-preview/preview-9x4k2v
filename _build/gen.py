import json,os
OUT='out'
gal=json.load(open('gal.json'))
ALLP=[{'i':p['i'],'cat':p['cat']} for p in json.load(open('picks.json'))]
SUB={'prayers':'prayers','curtain':'curtain','artglass':'design','sink':'design'}
CATNAME={'vitrazim':'ויטראז\'ים','copper':'נחושת ופליז','curtain':'פרוכות וארונות קודש','prayers':'תפילות על קירות','artglass':'עיצובים בזכוכית','sink':'עיצובים בזכוכית'}
ALT={'vitrazim':'עבודת ויטראז\' של יהודית יהלום','copper':'עבודת נחושת ופליז של יהודית יהלום','curtain':'פרוכת אמנותית של יהודית יהלום','prayers':'תפילה על קירות של יהודית יהלום','artglass':'זכוכית אמנותית של יהודית יהלום','sink':'עבודת זכוכית אמנותית של יהודית הjelום'}
ALT['urban']='עבודת אומנות אורבנית של יהודית יהלום'
ALT['paintings']='ציור אווירה של יהודית יהלום'
# round robin order for "all"
byc={}
for g in gal: byc.setdefault(g['cat'],[]).append(g['i'])
order=[];keys=list(byc)
while any(byc[k] for k in keys):
    for k in keys:
        if byc[k]: order.append((k,byc[k].pop(0)))
def figures(subset,thumb=True):
    out=[]
    for cat,i in subset:
        d=' data-cat="%s"'%('glass' if cat in SUB else cat)
        s=' data-sub="%s"'%SUB[cat] if cat in SUB else ''
        src='t-%d.jpg'%i if thumb else 'g-%d.jpg'%i
        out.append(f'<figure{d}{s}><img src="images/{src}" alt="{ALT[cat]}" loading="lazy" width="460" height="575"></figure>')
    return '\n'.join(out)
MARK='<svg class="mark" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="18.6" fill="none" stroke="#b8893a" stroke-width="1.5"/><path d="M20 8.5 29.6 25H10.4Z" fill="none" stroke="#b8893a" stroke-width="1.5"/><path d="M20 31.5 10.4 15h19.2Z" fill="none" stroke="#b8893a" stroke-width="1.5"/></svg>'
NAV=[('index.html','דף הבית'),('vitrazim.html','ויטראז\'ים'),('copper.html','נחושת ופליז'),('artglass.html','זכוכית אמנותית'),('index.html#gallery','גלריה'),('contact.html','צרו קשר')]
def head(title,desc,page):
    nav=''.join('<a href="%s"%s>%s</a>'%(u,' class="on"' if u==page else '',t) for u,t in NAV)
    mob=''.join(f'<a href="{u}">{t}</a>' for u,t in NAV)
    return f'''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex,nofollow">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;700&family=Rubik:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">דלג לתוכן</a>
<header class="site">
 <div class="wrap hdr">
  <a class="brand" href="index.html">{MARK}<span>אינטר ויטראז'<small>יהודית יהלום · אמנות לבתי כנסת</small></span></a>
  <nav class="main">{nav}</nav>
  <a class="btn gold sm call" href="tel:0526158570">052-6158570</a>
  <button class="burger" aria-label="תפריט" aria-expanded="false"><i></i><i></i><i></i></button>
 </div>
 <div class="mobnav">{mob}<a href="tel:0526158570" style="color:#b8893a;font-weight:700">להתקשרות: 052-6158570</a></div>
</header>
'''
FOOT=f'''<footer class="site">
 <div class="wrap">
  <div class="fgrid">
   <div>
    <h4>אינטר ויטראז' · יהודית יהלום</h4>
    <p style="max-width:340px">אמנות יהודית לבתי כנסת: ויטראז'ים, ריקועי נחושת ופליז, פרוכות אמנותיות וזכוכית אמנותית, בעבודת יד ובהתאמה אישית.</p>
   </div>
   <div><h4>עבודות</h4><ul>
    <li><a href="vitrazim.html">ויטראז'ים</a></li>
    <li><a href="copper.html">ריקועי נחושת ופליז</a></li>
    <li><a href="artglass.html">זכוכית אמנותית</a></li>
    <li><a href="curtain.html">פרוכות אמנותיות</a></li>
    <li><a href="prayers.html">תפילות על קירות</a></li>
    <li><a href="sink.html">כיור לנטילת ידיים</a></li>
    <li><a href="urban.html">אומנות אורבנית</a></li>
    <li><a href="paintings.html">ציורי אווירה</a></li>
   </ul></div>
   <div><h4>יצירת קשר</h4><ul>
    <li><a href="tel:0526158570">052-6158570</a></li>
    <li><a href="tel:0526158574">052-6158574</a></li>
    <li><a href="tel:039305005">03-9305005</a></li>
    <li><a href="mailto:InterVitra@gmail.com">InterVitra@gmail.com</a></li>
    <li>פתח תקווה</li>
    <li><a href="contact.html">צרו קשר</a></li>
   </ul></div>
  </div>
  <div class="copy">כל הזכויות שמורות ליהודית יהלום · האתר בהרצה, לא האתר הרשמי</div>
 </div>
</footer>
<div class="mbar"><a class="btn gold" href="tel:0526158570">התקשרו</a><a class="btn wa" href="https://wa.me/972526158570">וואטסאפ</a></div>
<script src="site.js"></script>
</body></html>'''
def cta(title,sub='נשמח לשוחח על הפרויקט שלכם'):
    return f'''<section class="band"><img src="images/band.jpg" alt="" loading="lazy"><div class="wrap in">
  <h2>{title}</h2><p>{sub}</p>
  <a class="btn gold" href="tel:0526158570">052-6158570</a> <a class="btn ghost" href="https://wa.me/972526158570">וואטסאפ</a>
</div></section>'''
def phero(h1,sub,img='images/band.jpg'):
    return f'''<section class="phero"><img src="{img}" alt=""><div class="wrap in"><h1>{h1}</h1><p>{sub}</p></div></section>'''
def catgrid(cats):
    d={'vitrazim':('ויטראז\'ים','חלונות, דלתות ומעקות עזרת נשים'),'copper':('נחושת ופליז','ארון קודש, בימה והקדשות'),'artglass':('זכוכית אמנותית','עומק, גוונים ואור'),'curtain':('פרוכות אמנותיות','לארון הקודש, בהתאמה אישית')}
    return ''.join(f'<a class="card" href="{k}.html"><img src="images/card-{k}.jpg" alt="" loading="lazy"><b>{d[k][0]}<i>{d[k][1]}</i></b></a>' for k in cats)
pages={}
# ---------- HOME ----------
home=head("יהודית יהלום · אמנות יהודית לבתי כנסת","ויטראז'ים, ריקועי נחושת ופליז, פרוכות וזכוכית אמנותית לבתי כנסת, בעבודת יד ובהתאמה אישית.","index.html")
home+=f'''<section class="hero"><img src="images/hero.jpg" alt="עבודת זכוכית אמנותית בצבעי כחול וזהב">
 <div class="wrap in"><span class="kicker">אמנות יהודית לבתי כנסת</span>
  <h1>האור נכנס מהחלון.<br>התפילה מקבלת צבע.</h1>
  <p>ויטראז'ים, ריקועי נחושת ופליז ופרוכות אמנותיות, בעבודת יד ובהתאמה אישית לכל מבנה, אור וקהילה.</p>
  <div class="btns"><a class="btn gold" href="tel:0526158570">התקשרו עכשיו</a><a class="btn ghost" href="https://wa.me/972526158570">וואטסאפ</a><a class="btn ghost" href="#gallery">לצפייה בעבודות</a></div>
 </div></section>
<section class="tight trust"><div class="wrap"><ul>
 <li><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#b8893a" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>ניסיון של שנים באמנות לבתי כנסת</li>
 <li><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#b8893a" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>התאמה אישית לכל מבנה וקהילה</li>
 <li><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#b8893a" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>עבודה בזכוכית ביטחונית</li>
 <li><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#b8893a" stroke-width="2"><path d="M20 6 9 17l-5-5"/></svg>עבודה עם אדריכלים וגופים ציבוריים</li>
</ul></div></section>
<section><div class="wrap">
 <div class="rv"><span class="eyebrow">מה אני עושה</span><h2>ארבע דרכים להכניס אמנות לבית הכנסת</h2></div>
 <div class="cards rv">{catgrid(['vitrazim','copper','artglass','curtain'])}</div>
</div></section>
<section id="gallery" style="background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)"><div class="wrap">
 <div class="rv"><span class="eyebrow">עבודות</span><h2>גלריה</h2><p class="lead">מבחר מהעבודות. אפשר לסנן לפי סוג העבודה.</p></div>
 <div class="gtabs rv" data-gallery>
  <button class="on" data-cat="all">הכל</button><button data-cat="vitrazim">ויטראז'ים</button><button data-cat="copper">נחושת ופליז</button><button data-cat="glass">זכוכית ופרוכות</button>
 </div>
 <div class="gsub" data-subwrap><button class="on" data-sub="all">הכל</button><button data-sub="prayers">תפילות על קירות</button><button data-sub="curtain">פרוכות וארונות קודש</button><button data-sub="design">עיצובים בזכוכית</button></div>
 <div class="grid">{figures(order)}</div>
 <button class="btn navy more" data-more>הצג עוד</button>
</div></section>
<section><div class="wrap split">
 <div class="rv"><span class="eyebrow">למה אני</span><h2>למה לבחור בעבודות שלי</h2>
  <ul class="ticks">
   <li>התאמה אישית לכל לקוח ולכל סגנון.</li>
   <li>שימוש בחומרים עמידים וחזקים במיוחד, המותאמים למקומות ציבוריים.</li>
   <li>ניסיון בעבודה עם בתי כנסת, אדריכלים וגופים ציבוריים.</li>
   <li>יצירות מוקפדות ואמנותיות שמשלבות מוטיבים יהודיים: שבעת המינים, חגי ישראל ושבטי ישראל.</li>
  </ul>
  <p>בעלת ניסיון של שנים בתחום האמנות היהודית לבתי כנסת, בוגרת לימודי אמנות, עם התמחות מיוחדת בויטראז'ים. היצירות משדרגות את חללי בתי הכנסת והופכות אותם למוקדי תפילה והשראה, בשילוב אמנות יהודית קלאסית ומודרנית.</p>
 </div>
 <div class="rv"><img src="images/band.jpg" alt="עבודת ויטראז' צבעונית בבית כנסת" loading="lazy"></div>
</div></section>
<section style="background:var(--sand)"><div class="wrap">
 <div class="rv"><span class="eyebrow">איך זה עובד</span><h2>תהליך העבודה</h2></div>
 <div class="steps rv">
  <div class="step"><span>1</span><b>שיחה והבנת הצורך</b>מקום, מידות, אור, קהל וסגנון. אפשר גם בשלב תכנון הבנייה.</div>
  <div class="step"><span>2</span><b>סקיצה ואישור</b>עיצוב, צבעים ופסוקים, עד לאישור סופי לפני ייצור.</div>
  <div class="step"><span>3</span><b>עבודה בעבודת יד</b>ייצור בכל טכניקה שנבחרה, בזכוכית ביטחונית ובחומרים עמידים.</div>
  <div class="step"><span>4</span><b>התקנה וליווי</b>התאמה למבנה, התקנה מסודרת וליווי גם אחרי המסירה.</div>
 </div>
</div></section>
'''+cta('עכשיו תורכם להפוך את בית הכנסת שלכם ליצירת אמנות')+FOOT
pages['index.html']=home
# ---------- INNER PAGES ----------
def inner(fn,h1,sub,paras,ticks,cat,cats_extra=None,count=12):
    body=head(f'{h1} · יהודית יהלום',sub,fn)
    body+=phero(h1,sub)
    body+='<section><div class="wrap split"><div class="rv">'
    body+=''.join(f'<p class="lead">{p}</p>' for p in paras)
    if ticks: body+='<ul class="ticks">'+''.join(f'<li>{t}</li>' for t in ticks)+'</ul>'
    body+='</div><div class="rv"><img src="images/card-%s.jpg" alt="%s" loading="lazy"></div></div></section>'%(cat,ALT.get(cat,''))
    sel=[(g['cat'],g['i']) for g in ALLP if g['cat']==cat][:count]
    if sel:
        body+='<section style="background:#fff;border-top:1px solid var(--line)"><div class="wrap"><div class="rv"><span class="eyebrow">מהעבודות</span><h2>דוגמאות</h2></div><div class="grid">'+figures(sel,thumb=True)+'</div></div></section>'
    body+=cta('נשמח לשוחח על הפרויקט שלכם')+FOOT
    pages[fn]=body
inner('vitrazim.html','ויטראז\'ים בחלונות ובדלתות בית כנסת','שילוב של מסורת, אור ויופי',
 ['עיצוב ויטראז\'ים ייחודיים בעבודת יד, המותאמים במיוחד לחלונות בתי כנסת ולמעקות עזרת נשים.',
  'כל יצירה מבוצעת בזכוכית ביטחונית איכותית, תוך הקפדה על בטיחות, עמידות ואסתטיקה.',
  'הויטראז\'ים שואבים השראה מעולמה העשיר של היודאיקה ומביאים לידי ביטוי מוטיבים של שבת, חגים, מסורת וסמלים יהודיים, בעיצוב מופשט ומכובד.',
  'כל פרויקט מותאם למבנה, לאור הטבעי ולרוח הקהילה.'],
 ['זכוכית ביטחונית, עמידה ובטוחה','מוטיבים יהודיים: שבעת המינים, חגי ישראל, שבטי ישראל','התאמה למבנה ולמידות','שילוב אמנות עכשווית עם שורשים במסורת'],'vitrazim',count=16)
inner('copper.html','ריקועי נחושת ופליז','אמנות מתכת עם נשמה יהודית',
 ['יצירות ריקוע בנחושת ופליז, בעיצוב ייחודי ובשלל טקסטורות.',
  'מתאים לארונות קודש, בימות תפילה וחזיתות של עזרת נשים, וגם כמתנה אישית לאירוע.',
  'כל יצירה חד-פעמית, נושאת תוכן, רגש ועבודת יד מוקפדת. אפשר להוסיף הקדשה אישית על גבי העבודה.'],
 ['ארון קודש ובימת תפילה','חזיתות עזרת נשים','מרכזים קהילתיים ומוסדות','הקדשה אישית בעבודת יד'],'copper',count=12)
inner('artglass.html','זכוכית אמנותית','עומק, גוונים ומשחקי אור',
 ['כל יצירה מתוכננת בהתאמה אישית לפי דרישות הלקוח, כולל בחירת נושאים, עיצובים ומיקום.',
  'עיצוב עם תחושת עומק מעניק מראה עשיר. מעברי גוונים עדינים יוצרים משחקי אור וצל שמוסיפים יופי ונופך ייחודי ליצירה.',
  'אפשר לשלב תפילות וטקסטים כמו "מודים", "עלינו לשבח", "קדיש" ועוד.'],
 ['ארון הקודש','חלונות פנימיים','בימת התפילה','קירות בית הכנסת'],'artglass',count=12)
inner('curtain.html','פרוכות אמנותיות לארון הקודש','עיצוב בהתאמה אישית',
 ['כאן תמצאו מגוון דוגמאות של פרוכות שיקנו לארון הקודש מראה מפואר ומרגש.',
  'הפרוכת עשויה מבד סאטן-R חזק ועמיד, מתאימה לכביסה ולגיהוץ ואינה דוהה לאורך זמן, בשילוב צבעים בהרמוניה.'],
 ['עיצוב מדויק לפי מידות הארון','פרוכת עבה עם בטנה איכותית','בחירת צבעים וסגנון אישית','הקדשה אישית ושם התורם','פרוכות לימי חג וחול, כולל דו-צדדית לימים הנוראים'],'curtain',count=12)
inner('prayers.html','תפילות על קירות בית הכנסת','להכניס יופי והדר לבית הכנסת',
 ['עיצוב תפילות על קירות בית הכנסת מעניק נופך ייחודי וקדוש, והופך את הקירות לעיטור אמנותי ומעורר השראה.',
  'התפילות מעוצבות לרוב על גבי זכוכית או פרספקס שקוף, בשילוב עיטורים מינימליסטיים ואפשרות להוסיף טקסטים.'],
 ['תפילת מודים דרבנן, בהתאמה לנוסח הקהילה','תפילת עלינו לשבח, קדיש ועוד','זכוכית או פרספקס שקוף','עיצוב מוקפד ומותאם למקום'],'prayers',count=12)
inner('sink.html','כיור לנטילת ידיים','זכוכית אמנותית בפינת הנטילה',
 ['פינת נטילת ידיים ממוקמת בלובי בית הכנסת ומשרתת את הבאים. שילוב של זכוכית אמנותית בקיר שמעל הכיור הופך את הפינה למרשימה ונותן לה עוצמה.',
  'הטכניקה היא תלת ממד בשילוב אבסטרקט ופסוקים, בגודל שמותאם לבית הכנסת לפי המידות הקיימות.',
  'אפשר לשלב הקדשה לעילוי נשמה או להצלחה על הזכוכית, עם שם התורם.'],
 ['זכוכית אקרילית אמנותית','תלת ממד, אבסטרקט ופסוקים','התאמה למידות הקיים','הקדשה אישית'],'sink',count=8)
inner('paintings.html','ציורי אווירה','ציורים בהשראת הויטראז\'ים',
 ['ציורי האווירה מושפעים מהויטראז\'ים, והצורות בהם תחומות כמו בויטראז\'.',
  'בדף זה ציורים שהשתתפו בתערוכות ברחבי הארץ. השתתפתי בתערוכות רבות בארץ ובחו"ל, בתערוכות יחיד וקבוצתיות.',
  'התערוכה הגדולה ביותר, שהוצגה במשך שנים על בניין עיריית פתח תקווה, הייתה חלק מזכייתה של העיר בפרס "ארץ ישראל יפה".'],
 [],'paintings',count=9)
inner('urban.html','אומנות אורבנית','להכניס יופי לרחוב ולסביבה העירונית',
 ['האמנות האורבנית נוכחת ברחובות העיר ומטרתה לטפח את המרחב הציבורי ולהוסיף לו נופך ייחודי.',
  'כל יצירה מתחברת לרוח העיר ולחיי התושבים, עם התאמה לנושאים הקרובים לליבם.'],
 ['עבודות ברזל מעוצב לצד יצירות פסיפס','חיפויי בניין העירייה בציורים אבסטרקטיים','תבליטי בטון בעיצוב אמנותי','ויטראז\'ים בקירות זכוכית של תחנות אוטובוס','תבליטים בציפויים מטאליים','עיצוב מגדלי מים','עבודות פסיפס ברחוב חיים עוזר'],'vitrazim',count=12)
# fix urban images: use urban-page images instead
urban_sel=[(g['cat'],g['i']) for g in gal]
pages['urban.html']=pages['urban.html']  # placeholder
CONTACT=head('צרו קשר · יהודית יהלום','לכל שאלה או בקשה, אני כאן בשבילכם.','contact.html')
CONTACT+=phero('לכל שאלה או בקשה, אני כאן בשבילכם','מוזמנים ליצור קשר בכל שעות היום עד השעה 18:00')
CONTACT+='''<section><div class="wrap"><div class="contact-grid rv">
 <div class="cbox"><h3>טלפון</h3><a href="tel:0526158570">052-615-8570</a><br><a href="tel:0526158574">052-615-8574</a></div>
 <div class="cbox"><h3>טלפון נוסף</h3><a href="tel:039305005">03-9305005</a></div>
 <div class="cbox"><h3>אימייל</h3><a href="mailto:InterVitra@gmail.com">InterVitra@gmail.com</a></div>
 <div class="cbox"><h3>וואטסאפ</h3><a href="https://wa.me/972526158570">לשליחת הודעה</a></div>
 <div class="cbox"><h3>אזור עבודה</h3><p class="hours">פתח תקווה והסביבה, ועבודות בכל הארץ</p></div>
 <div class="cbox"><h3>שעות</h3><p class="hours">כל שעות היום עד 18:00</p></div>
</div>
<div class="rv" style="margin-top:28px"><p class="lead">הדרך המהירה היא שיחה קצרה: ספרו לי על המקום, המידות והסגנון, ואשמח להציע כיוון.</p>
<a class="btn gold" href="tel:0526158570">התקשרו עכשיו</a> <a class="btn wa" href="https://wa.me/972526158570">וואטסאפ</a></div>
</div></section>'''+FOOT
pages['contact.html']=CONTACT
THANKS=head('תודה · יהודית יהלום','תודה על הפנייה.','thanks.html')
THANKS+='<section style="min-height:60vh;display:flex;align-items:center"><div class="wrap center"><h1>תודה שפניתם</h1><p class="lead">אחזור אליכם בהקדם האפשרי.</p><a class="btn gold" href="index.html">חזרה לדף הבית</a></div></section>'+FOOT
pages['thanks.html']=THANKS
for fn,html in pages.items():
    open(os.path.join(OUT,fn),'w',encoding='utf-8').write(html)
print('wrote',len(pages),'pages')
