const MODELS='models/';
const ANIMALS=[['cat','고양이','#ebe4e9'],['rabbit','토끼','#fff1ea'],['bear','곰','#c08a65'],['dog','강아지','#feecdf'],['fox','여우','#f3a465'],['wolf','늑대','#a89ea3'],['hamster','햄스터','#e0bb9f'],['mouse','쥐','#e2d6d6'],['lion','사자','#f8cd97'],['tiger','호랑이','#f8cd86'],['redpanda','랫서판다','#dd9b71'],['otter','수달','#a47a69'],['deer','사슴','#dc9d70'],['hedgehog','고슴도치','#fcefe6'],['penguin','펭귄','#6f6775']];
const EYES=[['button','단추눈'],['dot','점눈'],['flat','ㅍㅍ눈'],['happy','웃는눈'],['slit','실눈']];
const EYE_OWN={bear:'button',cat:'button',penguin:'dot'};
const EAR_OWN={cat:'#cdc6d0',rabbit:'#ffb3a9',bear:'#dba985',fox:'#fcf0e8',wolf:'#f8f1f0',hamster:'#f3d3c0',mouse:'#fccdd0',lion:'#fdeadb',tiger:'#fcf0e6',redpanda:'#fcece1',otter:'#8d6556',deer:'#fbdccd',hedgehog:'#f9d9cd'};
const TOPS=[['none','없음'],['tee','티셔츠'],['sweat','맨투맨'],['hoodie','후드티'],['knit','니트'],['over','오버핏'],['shirt','셔츠'],['blouse','블라우스'],['sailor','세일러'],['gothic','프릴 상의'],['peter','둥근 깃'],['frillblouse','프릴'],['cafe','카페'],['china','차이나'],['track','트레이닝'],['jersey','저지'],['zipup','집업'],['dress','원피스'],['sailordress','마린'],['jumpsuit','점프수트'],['officedress','오피스'],['evening','이브닝'],['party','파티'],['slim','슬림'],['onesie','동물 잠옷'],['gingersuit','진저맨'],['snowsuit','눈사람'],['santa','산타 상의'],['elf','엘프 상의'],['nordic','눈꽃 니트'],['santadress','산타'],['santagirl','산타 숄더'],['xmasdress','성탄절'],['treedress','트리'],['giftbox','선물상자'],['belldress','방울'],['angeldress','천사'],['croptop','크롭티'],['wraptop','저고리'],['scrub','수술복'],['polo','폴로 셔츠'],['gymtee','체육복'],['soccer','축구복'],['basket','농구복'],['baseball','야구 셔츠'],['cheer','치어 톱'],['rash','래시가드'],['ballgown','볼가운'],['princess','프린세스'],['mermaid','머메이드'],['minigown','미니'],['idoldress','아이돌'],['offshoulder','오프숄더'],['asymdress','언밸런스'],['babydoll','베이비돌'],['hanbok','한복'],['gonryong','곤룡포'],['dopo','도포'],['kimono','기모노'],['hanfu','한푸'],['qipao','치파오'],['aodai','아오자이'],['sari','사리'],['abaya','아바야'],['nurse','간호사'],['nun','수녀복'],['witch','마법사'],['jester','광대'],['pierrot','삐에로'],['frillclown','프릴 광대'],['armor','갑옷'],['ninja','닌자'],['tutu','발레복'],['skater','피겨'],['melon','수박'],['swimsuit','수영복'],['frillswim','프릴 수영'],['sailorswim','세라 수영'],['wetsuit','웨트슈트'],['pastelhood','파스텔'],['vividhood','비비드'],['harajuku','하라주쿠'],['sweetapron','스위트'],['ribbondress','리본 프릴'],['pinksailor','핑크 세라'],['classicdress','클래식'],['darkfrill','다크 프릴'],['sleevetop','토시 탑'],['hearttop','하트 탑'],['straptop','스트랩 탑'],['blockhood','배색 후드'],['sportzip','하트 저지'],['capeknit','숄 니트'],['frillknit','프릴 니트'],['openhood','트임 후드'],['crophood','크롭 후드'],['heartsweat','하트 티'],['heartvest','하트 조끼']];
const OUTERS=[['none','없음'],['cardigan','가디건'],['vest','니트 조끼'],['bolero','볼레로'],['coat','코트'],['trench','트렌치'],['padding','패딩'],['bomber','항공점퍼'],['rider','라이더'],['fleece','후리스'],['blazer','블레이저'],['suit','정장 재킷'],['gakuran','가쿠란'],['gakuranopen','오픈 교복'],['trackopen','오픈 저지'],['zipopen','오픈 집업'],['vneck','브이넥'],['corset','코르셋'],['cape','케이프'],['vampcape','망토'],['waistcoat','정장 조끼'],['tailcoat','연미복'],['furcape','털 망토'],['stagejacket','무대 재킷'],['stagecoat','무대 코트'],['tech','테크 재킷'],['furcoat','퍼 코트'],['varsity','야구 점퍼'],['denim','데님 재킷'],['duffle','더플코트'],['hoodzip','후드집업'],['labcoat','가운'],['patrol','경찰 셔츠'],['officer','제복 재킷'],['field','군복 재킷'],['tacvest','전술 조끼'],['firecoat','방화복'],['robe','로브'],['haori','하오리'],['pirate','해적 코트'],['princoat','왕자 코트'],['circuscoat','서커스'],['viking','털 조끼'],['hoodvest','후드 조끼'],['leopard','호피 재킷'],['blockcardi','배색 니트'],['windbreaker','바람막이']];
const BOTTOMS=[['none','없음'],['shorts','반바지'],['pants','긴바지'],['trackpants','트레이닝'],['skirt','치마'],['jerseyskirt','저지 치마'],['miniskirt','미니 주름'],['pleats','플리츠'],['hskirt','H라인'],['longskirt','롱스커트'],['overalls','멜빵바지'],['slacks','교복바지'],['widepants','와이드'],['frillskirt','프릴 치마'],['tierskirt','레이어드'],['highskirt','하이 치마'],['asymskirt','언밸런스'],['petticoat','패니어'],['jogger','조거'],['cargo','카고'],['firepants','방화 바지'],['hakama','하카마'],['decoskirt','데코 치마'],['darktier','티어드'],['panelcargo','배색 카고'],['hotpants','핫팬츠'],['stripepants','벌룬 바지']];
const SOCKS=[['none','없음'],['socks','하이삭스'],['loosesocks','루즈삭스'],['stripesocks','줄무늬'],['stocking','스타킹'],['frillsocks','프릴 삭스'],['garter','가터'],['legwarmer','레그워머']];
const SHOES=[['none','없음'],['platform','통굽 구두'],['maryjane','메리제인'],['sneakers','스니커즈'],['boots','부츠'],['longboots','롱부츠']];
const GLOVES=[['none','없음'],['gloves','장갑'],['frillcuffs','커프스'],['armwarmer','팔토시'],['pawgloves','냥 장갑']];
const ONEPIECE=['dress','sailordress','jumpsuit','officedress','evening','party','slim','onesie','gingersuit','snowsuit','santadress','santagirl','xmasdress','treedress','giftbox','belldress','angeldress','ballgown','princess','mermaid','minigown','idoldress','offshoulder','asymdress','babydoll','hanbok','gonryong','dopo','kimono','hanfu','qipao','aodai','sari','abaya','nurse','nun','witch','jester','pierrot','frillclown','armor','ninja','tutu','skater','melon','swimsuit','frillswim','sailorswim','wetsuit','harajuku','sweetapron','ribbondress','pinksailor','classicdress','darkfrill'],KNITTED=['knit','nordic','cardigan','vest','vneck','capeknit','frillknit','heartvest','blockcardi','legwarmer'];
const PATTERNS=[['plain','민무늬'],['stripe','줄무늬'],['check','체크'],['plaid','격자'],['tartan','타탄'],['glen','글렌체크'],['lace','레이스'],['damask','다마스크'],['flower','플라워'],['dot','땡땡이'],['star','별'],['camo','카모'],['argyle','아가일']];
const ACCS=[['ribbon','리본','head','#ff9fae'],['crown','왕관','head','#ffd36b'],['glasses','안경','face','#6a5248'],['scarf','목도리','neck','#f28f7c'],['bowtie','나비타이','neck','#7c8fd6'],['balloon','풍선','hand','#ff9c94'],['wand','별 지팡이','hand','#ffd873'],
  ['beanie','비니','head','#b7b3be'],['rainbowwig','무지개','head',''],['bombwig','폭탄머리','head','#4a3c38'],['bananawig','바나나','head','#ffd43f'],['cap','캡모자','head','#fbeceb'],['beret','베레모','head','#5b5663'],['earmuffs','귀마개','ear','#f6d9da'],['headphones','헤드폰','ear','#6d6876'],['muffler','머플러','neck','#7f6f92'],['necklace','목걸이','chain','#d9bf86'],['belt','벨트','waist','#57515c'],['watch','시계','wrist','#6c6672'],['backpack','백팩','back','#625b6b'],['bag','핸드백','hand','#b795dc'],['totebag','토트백','hand','#f3e4d0'],['shoulderbag','숄더백','hand','#f3e4d0'],['crossbag','크로스백','hand','#57505f'],
  ['necktie','넥타이','neck','#b5404c'],['schoolbow','교복 리본','neck','#b5404c'],['sailorknot','세라 리본','neck','#b5404c'],['bolotie','볼로타이','neck','#6a4a40'],['waistknit','니트 묶기','waist','#f3b9c2'],['sash','복대','waist','#b5404c'],
  ['headdress','머리 프릴','head','#4d4855'],['bonnet','보닛','head','#f3e6ea'],['bigbow','큰 리본','head','#8fa6e6'],['minihat','미니 모자','head','#4b4a63'],['veil','베일','head','#4d4855'],['sidebows','옆 리본','ear','#4d4855'],['twinbows','큰 옆 리본','ear','#54405f'],['stickers','스티커','cheek','#f39bc9'],['halfapron','프릴 치마','apron','#fbf5f1'],['flowerpins','꽃 장식','ear','#c2434f'],
  ['jabot','자보','neck','#fbf4f0'],['choker','초커','chain','#45414c'],['brooch','브로치','chain','#b5323f'],['cross','십자가','chain','#d9c9a8'],['pocketwatch','회중시계','chain','#e2bb6a'],
  ['apron','앞치마','apron','#fbf5f1'],['waistapron','반앞치마','apron','#fbf5f1'],['backbow','등 리본','back','#4d4855'],['tassel','노리개','waist','#c2434f'],['chain','체인','waist','#cfc7cf'],['harness','하네스','waist','#4b4554'],['heartbelt','하트 벨트','waist','#4b4554'],['bowchoker','리본 초커','chain','#f58fae'],['heartchain','하트 체인','chain','#d9d2de'],['towel','타월','wrist','#fbf5f1'],['idcard','사원증','chain','#6a5a94'],['pearls','진주','chain','#fdf8f6'],['earrings','귀걸이','ear','#fbf6f4'],['stole','퍼 숄','back','#f8ecee'],
  ...[['bearhood','곰','#f3dcc0'],['rabbithood','토끼','#f9c6cc'],['cathood','고양이','#857d8c'],['doghood','강아지','#f6e0c4'],['pandahood','판다','#fdf8f4'],['dinohood','공룡','#6f9a68'],['sharkhood','상어','#8fa8e0'],['foxhood','여우','#ee8f45'],['wolfhood','늑대','#9b93a2'],['penguinhood','펭귄','#59597f'],['unicornhood','유니콘','#f3e6f6'],['koalahood','코알라','#a39bab'],['reindeerhood','루돌프','#b57a4a'],['gingerhood','진저맨','#c17f45'],['snowhood','눈사람','#fdfaf8']].map(([k,l,c])=>[k,l,'hood',c]),
  ...[['pomtail','솜 꼬리','#fff8f0'],['cattail','냥 꼬리','#857d8c'],['foxtail','여우 꼬리','#ee8f45'],['wolftail','늑대 꼬리','#9b93a2'],['dinotail','공룡 꼬리','#6f9a68'],['sharktail','상어 꼬리','#8fa8e0'],['unitail','말 꼬리','#f5aecb']].map(([k,l,c])=>[k,l,'tail',c]),
  ['angelwings','천사 날개','back','#fffdfb'],['bellcollar','방울','neck','#b03442'],['bellbow','리본 방울','neck','#b03442'],['tiara','티아라','head','#f0d38a'],['flowercrown','화관','head','#f7a9b8'],['bridal','면사포','head','#fffaf6'],['officercap','장교모','head','#46507a'],['policecap','경찰모','head','#4a5684'],['pilotcap','기장 모자','head','#fdfaf6'],['nursecap','간호 모자','head','#fffdfb'],['surgcap','수술모','head','#9cc7d6'],['firehelmet','소방모','head','#d8453f'],['sailorhat','해군모','head','#fffaf4'],['deerstalker','탐정모','head','#a98562'],['gat','갓','head','#3d3842'],['ikseon','익선관','head','#8c2f3c'],
  ['piratehat','해적모','head','#4a4048'],['witchhat','마법 모자','head','#5b4a78'],['jesterhat','광대 모자','head',''],['conehat','고깔','head','#d64550'],['vikinghelm','바이킹','head','#a9a4b2'],['headgoggles','고글','head','#8a6a4f'],['swimcap','수영모','head','#8f9ee0'],['medmask','마스크','face','#fffdfd'],['foxmask','여우 가면','face','#fffaf4'],['lacemask','가면','face','#4b4450'],['gasmask','방독면','face','#5a5560'],['monocle','외알 안경','face','#e2bb6a'],['halfrims','반무테','face','#4b4450'],['sportgoggles','물안경','face','#f1ebe0'],['snorkel','스노클','face','#f1ebe0'],
  ['medpatch','흰 안대','face','#fffdfb'],['heartpatch','하트 안대','face','#ef5a72'],['piratepatch','해적 안대','face','#3d3842'],['rosepatch','장미 안대','face','#4b4450'],['stethoscope','청진기','chain','#5f7fae'],['medal','메달','chain','#f0c55c'],['whistle','호루라기','chain','#d8505f'],['badge','배지','chain','#eec66a'],['corsage','부토니에','chain','#fffaf6'],['ducktube','오리 튜브','waist','#ffd866'],['swimring','줄 튜브','waist','#fffaf6'],['batwings','박쥐 날개','back','#6b2f45'],
  ['sleepmask','수면안대','face','#fdf4f6'],['eyepatch','안대','face','#4b4450'],['bandaid','반창고','cheek','#f6cfae'],['rednose','빨간 코','nose','#e0323f'],['glownose','루돌프 코','nose','#ff2d3a'],
  ['starpin','별 핀','pin','#ffd35c'],['heartpin','하트 핀','pin','#ef5a72'],['snowpin','눈꽃 핀','pin','#bcd7f5'],['hollypin','홀리 핀','pin','#c43f4c'],['tophat','실크햇','head','#4b4450'],['treestar','큰 별','head','#ffd35c'],['lights','꼬마전구','string','#4c7a52'],['bellband','방울 리본','head','#b03442'],['elfhat','엘프 모자','head','#4c7a52'],
  ...[['antlerband','사슴뿔','head'],['cane','사탕 봉','hand'],['gift','선물상자','hand'],['wreath','리스','hand'],['minitree','미니 트리','hand'],['snowglobe','스노우볼','hand'],['candle','촛불','hand'],['xmassock','양말','hand']].map(x=>[...x,'',1]),
  ...[['vstick','브이 봉','hand'],['heartstick','하트 봉','hand'],['bubble','말풍선','hand'],['bouquet','꽃다발','hand'],['cake','케이크','hand'],['plush','곰인형','hand'],['mic','마이크','hand'],['lightstick','응원봉','hand'],['camera','카메라','hand'],['phone','휴대폰','hand'],['foldfan','부채','hand'],['magnifier','돋보기','hand'],['lollipop','막대사탕','hand'],['icecream','아이스크림','hand'],['popcorn','팝콘','hand'],['book','책','hand'],['letter','편지','hand'],['clipboard','클립보드','hand'],['briefcase','서류가방','hand'],['medkit','구급상자','hand'],['syringe','주사기','hand'],['potion','물약','hand'],['sword','검','hand'],['lantern','등불','hand'],['parasol','양산','hand'],['megaphone','메가폰','hand'],['trophy','트로피','hand'],['racket','라켓','hand'],['ball','축구공','hand'],['basketball','농구공','hand'],['pompom','응원 수술','hand'],['octo','문어','hand'],['octomad','화난 문어','hand'],['octosad','슬픈 문어','hand'],['snake','뱀','hand'],['skull','두개골','hand'],['inkbrush','서예붓','hand'],['bento','도시락','hand'],['bunnyband','토끼 귀','head'],['catband','고양이 귀','head'],['devilband','악마 뿔','head'],['halo','천사 링','head'],['heartband','하트 띠','head'],['partyhat','고깔모자','head'],['sprout','새싹','head'],['santahat','산타 모자','head'],['heartglasses','하트 안경','face'],['starglasses','별 안경','face'],['sunglasses','선글라스','face'],['pixelglasses','도트 안경','face']].map(x=>[...x,'',1])];
const STICKS=['vstick','heartstick','bubble','cane','mic','lightstick','foldfan','magnifier','lollipop','icecream','syringe','potion','sword','lantern','parasol','megaphone','trophy','racket','inkbrush','snake'],BAGS=['bag','totebag','shoulderbag','crossbag'],WIGS=['rainbowwig','bombwig','bananawig'],HUGS=['octo','octomad','octosad','skull','bento','book','camera','phone','clipboard','ball','basketball','briefcase','medkit','letter','popcorn','bouquet','cake','plush','gift','wreath','minitree','snowglobe','candle','xmassock'];
const ALSO={'Y2K':['heartglasses','starglasses','sunglasses','pixelglasses','frillknit','crophood','heartsweat','heartvest','windbreaker','armwarmer','pawgloves','harness','stripesocks','twinbows'],'웨딩':['earrings','veil','stole'],'판타지':['eyepatch','rosepatch','heartpatch','foxmask','lacemask','gasmask','cape','furcape','batwings','angelwings','monocle','robe'],'스포츠':['jogger','whistle','swimring','ducktube','sportgoggles','medal','track','zipup','trackopen','zipopen'],'직업':['badge','gasmask','medmask','apron'],'아이돌':['stagejacket','stagecoat','offshoulder','cap','chain'],'하이틴':['cardigan','croptop','jogger','cargo','sweat','bag','watch','glasses'],'전통의상':['foxmask','gat','robe']};
const HOOD_MARK={sharkhood:'Teeth',gingerhood:'Icing',koalahood:'Koala',penguinhood:'Penguin',bearhood:'Bear'},HOOD_TRIM=['cathood','wolfhood','sharkhood','penguinhood'],HOOD_BARE=['penguinhood','gingerhood','snowhood','lights','rednose','glownose'],SIDED=['eyepatch','medpatch','heartpatch','piratepatch','rosepatch','monocle'],COSTUME=['onesie','gingersuit','snowsuit'];
const PLACES=[['머리','head','ear','pin'],['얼굴','face','cheek','nose'],['목','neck','chain'],['몸','hand','wrist','waist','apron','back','string','tail'],['후드','hood']];
const wearing=(l,top,color,more)=>[l,{top,color,pattern:'plain',outer:'none',color3:'#a797a6',pattern3:'plain',bottom:'shorts',color2:'#55525f',pattern2:'plain',sock:'none',color4:'#4b4852',pattern4:'plain',glove:'none',color5:'#4d4855',pattern5:'plain',shoe:'none',color6:'#4b4453',pattern6:'plain',sleeve:'down',acc:[],...more}];
const frilly=(l,top,color,bottom,acc,more)=>wearing(l,top,color,{bottom,color2:color,sock:'socks',color4:'#45414c',acc,...more});
const suited=(l,outer,acc,more)=>wearing(l,'shirt','#fffaf4',{outer,color3:'#4a4653',bottom:'slacks',color2:'#4a4653',acc,...more});
const jerseyMaid=(l,color,frill,bow)=>wearing(l,'jersey',color,{bottom:'jerseyskirt',color2:color,sock:'stripesocks',color4:color,acc:['headdress','twinbows','halfapron','stickers'],accC:{headdress:color,twinbows:bow,halfapron:frill}});
const pajama=(l,k,color,tail,more)=>wearing(l,'onesie',color,{bottom:'none',acc:[k+'hood',tail],...more});
const SETS=[['일상복',[
  wearing('후드티','hoodie','#b9b6c0'),wearing('맨투맨','sweat','#f3dfc0'),wearing('니트','knit','#f1ddc0'),wearing('가디건','shirt','#fffaf4',{outer:'cardigan'}),
  wearing('셔츠','shirt','#fffaf4'),wearing('블라우스','blouse','#fffaf4',{bottom:'pleats'}),wearing('조끼','shirt','#fffaf4',{outer:'vest',color3:'#ecd3b3'}),wearing('트레이닝','track','#4c4a57',{bottom:'trackpants',color2:'#4c4a57'}),wearing('오픈 저지','tee','#fffaf4',{outer:'trackopen',color3:'#4c4a57',bottom:'trackpants',color2:'#4c4a57'}),
  wearing('집업','zipup','#efe4dc',{bottom:'pants'}),wearing('오픈 집업','tee','#8f8b9a',{outer:'zipopen',color3:'#efe4dc',bottom:'pants'}),wearing('볼레로','blouse','#efe4e4',{outer:'bolero',color3:'#565260',bottom:'skirt',color2:'#8b8690'}),wearing('오버핏','over','#efe3e3',{bottom:'pants'}),wearing('원피스','sailordress','#f8ece9'),
  wearing('멜빵','tee','#fffaf4',{bottom:'overalls',color2:'#5f7096'}),wearing('점프수트','jumpsuit','#77707f'),wearing('파자마','shirt','#f6e8e6',{pattern:'plaid',bottom:'pants',color2:'#f6e8e6',pattern2:'plaid'}),wearing('홈웨어','sweat','#c9b3a6',{color2:'#ecd5c6'})]],
 ['교복',[
  wearing('블레이저','shirt','#fffaf4',{outer:'blazer',color3:'#46517a',bottom:'slacks',color2:'#8c8790',acc:['necktie']}),
  wearing('재킷 치마','shirt','#fffaf4',{outer:'blazer',color3:'#46517a',bottom:'pleats',color2:'#59627f',pattern2:'plaid',sock:'socks',acc:['schoolbow']}),
  wearing('세라 하복','sailor','#fbf5f0',{bottom:'pleats',color2:'#47527a',sock:'socks',acc:['sailorknot']}),wearing('세라 니트','sailor','#fbf5f0',{outer:'cardigan',color3:'#efd9ba',bottom:'pleats',color2:'#47527a',sock:'socks',acc:['sailorknot']}),wearing('세라 남색','sailor','#fbf5f0',{outer:'cardigan',color3:'#4d587f',bottom:'pleats',color2:'#8c8790',sock:'loosesocks',color4:'#fbf6f1',acc:['sailorknot']}),
  wearing('세라 동복','sailor','#4d587f',{bottom:'pleats',color2:'#47527a',sock:'stocking',acc:['sailorknot']}),
  wearing('가쿠란','shirt','#fffaf4',{outer:'gakuran',color3:'#4b4753',bottom:'slacks',color2:'#4b4753'}),wearing('오픈 교복','shirt','#fffaf4',{outer:'gakuranopen',color3:'#4b4753',bottom:'slacks',color2:'#4b4753'}),
  wearing('교복 치마','shirt','#fffaf4',{outer:'gakuran',color3:'#4b4753',bottom:'pleats',color2:'#4b4753',sock:'socks'}),
  wearing('넥타이','shirt','#fffaf4',{bottom:'slacks',color2:'#59627f',pattern2:'plaid',acc:['necktie']}),wearing('셔츠 치마','shirt','#fffaf4',{sleeve:'roll',bottom:'pleats',color2:'#59627f',pattern2:'plaid',sock:'socks',acc:['schoolbow']}),
  wearing('니트 조끼','shirt','#fffaf4',{outer:'vest',color3:'#f0d9b8',bottom:'pleats',color2:'#59627f',pattern2:'plaid',sock:'socks',acc:['necktie']}),
  wearing('가디건','shirt','#fffaf4',{outer:'cardigan',color3:'#efd9ba',bottom:'pleats',color2:'#59627f',pattern2:'plaid',sock:'socks',acc:['schoolbow']}),
  wearing('오버핏','shirt','#fffaf4',{outer:'vneck',color3:'#a39da6',bottom:'pleats',color2:'#59627f',pattern2:'plaid',sock:'socks',acc:['necktie']}),
  wearing('갸루','shirt','#fffaf4',{bottom:'miniskirt',color2:'#59627f',pattern2:'plaid',sock:'loosesocks',color4:'#fbf6f1',acc:['schoolbow','waistknit']}),
  wearing('불량','tee','#fffaf4',{outer:'gakuranopen',color3:'#4b4753',bottom:'widepants',color2:'#4b4753',acc:['sash']})]],
 ['포멀',[
  wearing('넥타이','shirt','#fffaf4',{bottom:'slacks',color2:'#4a4653',acc:['necktie'],accC:{necktie:'#5b4a78'}}),
  wearing('정장','shirt','#fffaf4',{outer:'suit',color3:'#4a4653',bottom:'slacks',color2:'#4a4653',acc:['necktie'],accC:{necktie:'#6b4a72'}}),
  wearing('스커트','shirt','#fffaf4',{outer:'suit',color3:'#4a4653',bottom:'hskirt',color2:'#4a4653',sock:'socks',acc:['bolotie'],accC:{bolotie:'#4a4653'}}),
  wearing('사원증','peter','#fffaf4',{bottom:'hskirt',color2:'#4a4653',sock:'socks',acc:['idcard']}),wearing('리본','peter','#fffaf4',{bottom:'hskirt',color2:'#4a4653',sock:'socks',acc:['schoolbow'],accC:{schoolbow:'#b7a0cf'}}),
  wearing('가디건','shirt','#fffaf4',{outer:'cardigan',color3:'#c4aca0',bottom:'hskirt',color2:'#4a4653',sock:'socks',acc:['idcard']}),wearing('베스트','shirt','#fffaf4',{outer:'waistcoat',color3:'#4a4653',bottom:'hskirt',color2:'#4a4653',sock:'socks'}),
  wearing('오피스','officedress','#4d4a5c',{sock:'socks',acc:['pearls']}),
  wearing('이브닝','evening','#4a4458',{sock:'socks',acc:['choker']}),wearing('파티','party','#f7c0cb',{sock:'socks',color4:'#fffaf6',acc:['backbow'],accC:{backbow:'#ee93a6'}}),wearing('슬림','slim','#6d2f45',{acc:['pearls']}),wearing('숄 드레스','slim','#4a4458',{acc:['stole','earrings']})]],
 ['동물 잠옷',[
  pajama('곰','bear','#f3dcc0','pomtail'),pajama('토끼','rabbit','#f9c6cc','pomtail'),pajama('고양이','cat','#857d8c','cattail'),pajama('강아지','dog','#f6e0c4','cattail',{accC:{cattail:'#c79a69'}}),
  pajama('판다','panda','#59525f','pomtail'),pajama('공룡','dino','#6f9a68','dinotail'),pajama('상어','shark','#8fa8e0','sharktail'),pajama('여우','fox','#ee8f45','foxtail'),
  pajama('늑대','wolf','#9b93a2','wolftail'),pajama('펭귄','penguin','#59597f','pomtail',{accC:{pomtail:'#59597f'}}),pajama('유니콘','unicorn','#f3e6f6','unitail',{acc:['unicornhood','unitail','angelwings']}),pajama('코알라','koala','#a39bab','pomtail',{accC:{pomtail:'#c9c1cf'}})]],
 ['크리스마스',[
  wearing('산타','santa','#b03442',{bottom:'pants',color2:'#b03442',acc:['santahat'],accC:{santahat:'#b03442'}}),wearing('산타 망토','santadress','#b03442',{outer:'furcape',color3:'#b03442',sock:'socks',acc:['santahat'],accC:{santahat:'#b03442'}}),
  wearing('루돌프','onesie','#b57a4a',{acc:['reindeerhood','pomtail','bellcollar','glownose']}),wearing('눈사람','snowsuit','#fdfaf8',{acc:['snowhood','tophat','scarf'],accC:{scarf:'#c43f4c'}}),
  wearing('트리','treedress','#4c7a52',{sock:'socks',color4:'#6f4a35',acc:['treestar','lights','schoolbow'],accC:{schoolbow:'#c43f4c'}}),wearing('선물상자','giftbox','#c43f4c',{acc:['bigbow'],accC:{bigbow:'#c43f4c'}}),
  wearing('진저맨','gingersuit','#c17f45',{acc:['gingerhood','bowtie'],accC:{bowtie:'#c43f4c'}}),wearing('엘프','elf','#4c7a52',{bottom:'pants',color2:'#4c7a52',acc:['elfhat']}),
  wearing('눈꽃 니트','nordic','#b03442',{color2:'#5a4a52',sock:'socks',color4:'#fdfaf8'}),
  wearing('파자마','shirt','#c43f4c',{pattern:'plaid',bottom:'pants',color2:'#c43f4c',pattern2:'plaid',acc:['santahat'],accC:{santahat:'#c43f4c'}}),wearing('산타 숄더','santagirl','#b03442',{sock:'socks',acc:['santahat','choker'],accC:{santahat:'#b03442'}}),
  wearing('성탄절','xmasdress','#a82f3e',{acc:['santahat','backbow'],accC:{backbow:'#a82f3e',santahat:'#a82f3e'}}),
  wearing('방울','belldress','#f3c659',{sock:'socks',color4:'#8c5340',acc:['bellband']}),wearing('천사','angeldress','#fdf9f6',{acc:['halo','angelwings']})]],
 ['아이돌',[
  wearing('프레피','shirt','#fffaf4',{outer:'blazer',color3:'#b5404c',pattern3:'plaid',bottom:'pleats',color2:'#b5404c',pattern2:'plaid',sock:'socks',color4:'#fbf6f1',acc:['beret','schoolbow'],accC:{beret:'#b5404c',schoolbow:'#3d3842'}}),
  wearing('큐트','idoldress','#f9c0cc',{sock:'socks',color4:'#fffaf6',acc:['sidebows'],accC:{sidebows:'#f08fa3'}}),
  wearing('시크','shirt','#fffaf4',{outer:'stagejacket',color3:'#4a4653',bottom:'tierskirt',color2:'#4a4653',sock:'stocking',color4:'#45414c',acc:['choker']}),wearing('스테이지','shirt','#fffaf4',{outer:'stagecoat',color3:'#fdf9f6',bottom:'slacks',color2:'#46517a',acc:['beret'],accC:{beret:'#46517a'}}),
  wearing('테크웨어','tee','#3d3a45',{outer:'tech',color3:'#4c4856',bottom:'cargo',color2:'#45414f',acc:['headphones'],accC:{headphones:'#5b4a78'}}),
  wearing('오프숄더','offshoulder','#4a4653',{acc:['choker'],accC:{choker:'#45414c'}}),wearing('언밸런스','asymdress','#fdf9f6',{sock:'socks',color4:'#46517a',acc:['sidebows'],accC:{sidebows:'#46517a'}}),
  wearing('퍼','slim','#b9a3d8',{outer:'furcoat',color3:'#e6dcf6',sock:'socks',color4:'#fffaf6',acc:['beret'],accC:{beret:'#e6dcf6'}}),wearing('데빌','gothic','#6b2f45',{bottom:'tierskirt',color2:'#6b2f45',sock:'stocking',acc:['devilband','batwings']})]],
 ['직업',[
  wearing('간호사','nurse','#fdf3f3',{sock:'socks',color4:'#fffaf6',acc:['nursecap','stethoscope']}),wearing('의사','shirt','#dfe9f6',{outer:'labcoat',color3:'#fdfbf9',bottom:'slacks',color2:'#5a5868',acc:['stethoscope']}),wearing('수술복','scrub','#6fae9a',{bottom:'pants',color2:'#6fae9a',acc:['surgcap','medmask'],accC:{surgcap:'#6fae9a'}}),wearing('환자','shirt','#dbe8f5',{pattern:'stripe',bottom:'pants',color2:'#dbe8f5',pattern2:'stripe',acc:['medpatch']}),
  wearing('경찰','tee','#fffaf4',{outer:'patrol',color3:'#4a5684',bottom:'slacks',color2:'#3b456b',acc:['policecap']}),wearing('소방관','tee','#4a4552',{outer:'firecoat',color3:'#ee9440',bottom:'firepants',color2:'#ee9440',acc:['firehelmet']}),wearing('파일럿','shirt','#fffaf4',{outer:'officer',color3:'#46507a',bottom:'slacks',color2:'#46507a',acc:['pilotcap']}),
  wearing('해군','sailor','#fbf5f0',{bottom:'slacks',color2:'#fbf5f0',acc:['sailorhat','sailorknot'],accC:{sailorknot:'#47527a'}}),wearing('군인','tee','#5f5c42',{outer:'field',color3:'#7f7a58',pattern3:'camo',bottom:'cargo',color2:'#7f7a58',pattern2:'camo',acc:['beret'],accC:{beret:'#4f5a3f'}}),wearing('장교','shirt','#f3ead6',{outer:'officer',color3:'#6d6a50',bottom:'slacks',color2:'#6d6a50',acc:['officercap'],accC:{officercap:'#6d6a50'}}),
  wearing('특수부대','over','#4a4653',{outer:'tacvest',color3:'#4f4b58',bottom:'cargo',color2:'#4a4653',acc:['headgoggles'],accC:{headgoggles:'#4b4450'}}),wearing('탐정','shirt','#fffaf4',{outer:'trench',color3:'#c39a70',pattern3:'glen',bottom:'slacks',color2:'#6b5648',acc:['deerstalker','necktie'],accC:{necktie:'#6b4a35'}}),
  wearing('기자','shirt','#fffaf4',{sleeve:'roll',outer:'waistcoat',color3:'#4d4a5c',bottom:'slacks',color2:'#4d4a5c',acc:['beret','idcard','halfrims'],accC:{beret:'#8d8794'}}),wearing('연구원','knit','#9db4d6',{outer:'labcoat',color3:'#fdfbf9',bottom:'slacks',color2:'#5a5868',acc:['glasses','idcard']}),
  wearing('죄수 주황','jumpsuit','#ee9440',{}),wearing('죄수복','scrub','#5a5560',{pattern:'stripe',bottom:'pants',color2:'#5a5560',pattern2:'stripe',acc:['beanie'],accC:{beanie:'#5a5560'}})]],
 ['전통의상',[
  wearing('한복','hanbok','#fdf6f2',{acc:['flowerpins'],accC:{flowerpins:'#cf5a6e'}}),wearing('도포','dopo','#8fa3bd',{acc:['gat']}),wearing('곤룡포','gonryong','#b4323c',{acc:['ikseon']}),
  wearing('기모노','kimono','#4a4048',{pattern:'flower',acc:['flowerpins']}),wearing('유카타','kimono','#a9bcec',{pattern:'flower'}),wearing('하오리','wraptop','#e9e6ee',{outer:'haori',color3:'#46465a',bottom:'hakama',color2:'#8f8ba0'}),wearing('하카마','wraptop','#fdf6f2',{bottom:'hakama',color2:'#8c3f55',acc:['bigbow'],accC:{bigbow:'#8c3f55'}}),
  wearing('한푸','hanfu','#fbf7fd',{acc:['flowerpins'],accC:{flowerpins:'#9a86cf'}}),wearing('한푸 도포','dopo','#7fa89a',{outer:'robe',color3:'#eef4ef'}),wearing('치파오','qipao','#b5323f',{pattern:'damask',acc:['flowerpins']}),wearing('아오자이','aodai','#fdf8f2',{bottom:'none',acc:['pearls']}),
  wearing('사리','sari','#f3c659',{acc:['earrings'],accC:{earrings:'#eec66a'}}),wearing('아바야','abaya','#4a4550',{acc:['veil']})]],
 ['웨딩',[
  wearing('볼가운','ballgown','#fdf9f6',{acc:['bridal','pearls']}),wearing('프린세스','princess','#fdf9f6',{acc:['tiara','pearls']}),wearing('머메이드','mermaid','#fdf9f6',{pattern:'lace',acc:['bridal']}),wearing('미니','minigown','#fdf9f6',{sock:'socks',color4:'#fffaf6',acc:['flowercrown']}),
  wearing('블랙','princess','#4a4653',{acc:['veil','cross']}),
  suited('턱시도','suit',['bowtie','corsage'],{accC:{bowtie:'#3d3842'}}),suited('흰 턱시도','tailcoat',['bowtie','corsage'],{color3:'#fdf9f6',color2:'#fdf9f6',accC:{bowtie:'#3d3842',corsage:'#f7a9b8'}})]],
 ['판타지',[
  wearing('해적','frillblouse','#fffaf4',{outer:'pirate',color3:'#8c3444',bottom:'slacks',color2:'#4a4048',acc:['piratehat','piratepatch']}),wearing('바이킹','tee','#d9c4a3',{outer:'viking',color3:'#8a6a4f',bottom:'pants',color2:'#6b5648',acc:['vikinghelm']}),wearing('닌자','ninja','#4c4658',{bottom:'none',sock:'stocking',color4:'#3a3644',acc:['medmask'],accC:{medmask:'#4c4658'}}),
  wearing('기사','armor','#efe6e4',{sock:'stocking',color4:'#8f8b9a'}),wearing('왕자','frillblouse','#fffaf4',{outer:'princoat',color3:'#46517a',bottom:'slacks',color2:'#f3ece4',acc:['crown']}),wearing('마법사','witch','#5b4a78',{sock:'stripesocks',color4:'#5b4a78',acc:['witchhat']}),wearing('흑마법사','gothic','#45414c',{outer:'cape',color3:'#4c3f63',bottom:'frillskirt',color2:'#45414c',sock:'stocking',acc:['witchhat','cross'],accC:{witchhat:'#45414c'}}),
  wearing('광대','jester','#5b4a86',{sock:'stripesocks',color4:'#5b4a86',acc:['jesterhat','rednose']}),wearing('삐에로','pierrot','#d64550',{bottom:'none',shoe:'maryjane',color6:'#c43f4c',acc:['conehat','rednose']}),wearing('프릴 광대','frillclown','#d64550',{sock:'socks',color4:'#fbf4ee',shoe:'maryjane',color6:'#c43f4c',acc:['bonnet','rednose'],accC:{bonnet:'#d64550'}}),wearing('서커스','frillblouse','#fdf7f0',{outer:'circuscoat',color3:'#3f4a7c',bottom:'stripepants',color2:'#d64550',shoe:'boots',color6:'#4a3f48',acc:['tophat','bowtie','rednose'],accC:{tophat:'#4b4450',bowtie:'#d64550'}}),wearing('스팀펑크','frillblouse','#f3e6d0',{outer:'corset',color3:'#7a5340',bottom:'tierskirt',color2:'#8a6a4f',sock:'stocking',color4:'#5a4236',acc:['headgoggles','pocketwatch']}),wearing('사이버','croptop','#3d3a45',{outer:'tech',color3:'#5a3f8a',bottom:'hskirt',color2:'#3d3a45',sock:'stocking',color4:'#3d3a45',acc:['headgoggles'],accC:{headgoggles:'#b08af0'}}),
  wearing('수녀','nun','#4a4652',{sock:'socks',acc:['veil']}),wearing('신관','angeldress','#fdf9f6',{outer:'robe',color3:'#fdf9f6',acc:['halo']}),wearing('마왕','frillblouse','#4a4653',{outer:'vampcape',color3:'#4a2f45',bottom:'slacks',color2:'#45414c',acc:['devilband','brooch']}),wearing('연금술사','shirt','#e9dcc4',{sleeve:'roll',outer:'waistcoat',color3:'#6b5648',bottom:'slacks',color2:'#5a4a52',acc:['monocle','pocketwatch']})]],
 ['스포츠',[
  wearing('수영복','swimsuit','#8f9ee0',{bottom:'none',acc:['swimcap']}),wearing('프릴 수영','frillswim','#f7a9b8',{bottom:'none',acc:['swimring']}),wearing('세라 수영','sailorswim','#46517a',{bottom:'none',acc:['sailorhat']}),wearing('래시가드','rash','#fdf9f6',{bottom:'shorts',color2:'#46517a',acc:['sportgoggles']}),wearing('웨트슈트','wetsuit','#4c4856',{bottom:'none',acc:['sportgoggles']}),wearing('수박','melon','#e8505c',{acc:['ducktube']}),
  wearing('축구','soccer','#8fa8e0',{color2:'#fbf6f1',sock:'socks',color4:'#fbf6f1'}),wearing('농구','basket','#c43f4c',{color2:'#c43f4c',sock:'socks',color4:'#fbf6f1'}),wearing('야구','baseball','#fbf6f0',{bottom:'pants',color2:'#fbf6f0',acc:['cap'],accC:{cap:'#46517a'}}),wearing('테니스','polo','#fdf9f6',{bottom:'miniskirt',color2:'#fdf9f6',sock:'socks',color4:'#fbf6f1',acc:['cap']}),
  wearing('체육복','gymtee','#fdf9f6',{bottom:'trackpants',color2:'#46517a',acc:['whistle']}),wearing('치어리더','cheer','#fdf9f6',{bottom:'miniskirt',color2:'#46517a',sock:'socks',color4:'#fbf6f1',acc:['bigbow'],accC:{bigbow:'#46517a'}}),wearing('발레','tutu','#fbd0d8',{sock:'stocking',color4:'#fdeef0',acc:['tiara']}),wearing('피겨','skater','#8f9ee0',{sock:'stocking',color4:'#f3dccb',acc:['medal']})]],
 ['하이틴',[
  wearing('스타디움','tee','#fffaf4',{outer:'varsity',color3:'#46517a',bottom:'pleats',color2:'#8c8790',sock:'socks',color4:'#fbf6f1',acc:['cap'],accC:{cap:'#46517a'}}),wearing('데님','croptop','#fbd3da',{outer:'denim',color3:'#7f9ac9',bottom:'hskirt',color2:'#7f9ac9',sock:'loosesocks',color4:'#fbf6f1'}),wearing('더플코트','knit','#f1ddc0',{outer:'duffle',color3:'#8a6f68',bottom:'pleats',color2:'#59627f',pattern2:'tartan',sock:'socks',acc:['muffler']}),
  wearing('아가일','shirt','#fffaf4',{outer:'vest',color3:'#c9b7dd',pattern3:'argyle',bottom:'miniskirt',color2:'#6d6487',sock:'loosesocks',color4:'#fbf6f1',acc:['schoolbow'],accC:{schoolbow:'#6d6487'}}),wearing('후드집업','croptop','#fdf9f6',{outer:'hoodzip',color3:'#d5cbe6',bottom:'jogger',color2:'#c9c4cc',acc:['headphones']}),wearing('카고','croptop','#e9e2d0',{bottom:'cargo',color2:'#8c8468',acc:['chain','cap'],accC:{cap:'#6f6a54'}}),
  wearing('베이비돌','babydoll','#fbd3da',{sock:'socks',color4:'#fffaf6',acc:['ribbon']}),wearing('스케이터','over','#4a4653',{pattern:'check',bottom:'widepants',color2:'#7f9ac9',acc:['beanie','backpack']})]],
 ['고딕과 로리타',[
  frilly('고딕','gothic','#4d4855','frillskirt',['headdress','sidebows']),frilly('스위트','gothic','#f5c1cb','tierskirt',['bonnet','sidebows'],{sock:'socks',color4:'#fbf1ef',accC:{sidebows:'#f0a5b4',bonnet:'#f8d3da'}}),
  frilly('클래식','peter','#47527a','frillskirt',['minihat','schoolbow'],{accC:{schoolbow:'#3d4668',minihat:'#47527a'}}),frilly('펑크','gothic','#45414c','frillskirt',['sidebows','chain'],{color2:'#a8444c',pattern2:'tartan',accC:{sidebows:'#a8444c'}}),
  frilly('하프 고딕','peter','#4d4855','highskirt',['bigbow','cross'],{accC:{bigbow:'#4d4855'}}),frilly('프릴 고딕','gothic','#75629a','tierskirt',['bonnet','schoolbow','backbow'],{accC:{bonnet:'#75629a',schoolbow:'#5d4c80',backbow:'#5d4c80'}}),
  wearing('뱀파이어','frillblouse','#fffaf4',{outer:'vampcape',color3:'#4c465c',bottom:'slacks',color2:'#45414c',acc:['jabot','brooch']}),
  frilly('수녀','peter','#4d4855','frillskirt',['veil','cross']),frilly('차이나','china','#4a4552','frillskirt',['flowerpins','tassel'])]],
 ['메이드와 집사',[
  frilly('클래식','gothic','#4d4855','frillskirt',['headdress','apron'],{accC:{headdress:'#fbf1ec'}}),frilly('프릴','gothic','#f5c1cb','tierskirt',['bonnet','apron'],{color4:'#fbf1ef',accC:{bonnet:'#f8d3da'}}),
  frilly('고딕','gothic','#45414c','tierskirt',['headdress','sidebows','apron','cross']),frilly('카페','cafe','#4d4855','frillskirt',['headdress','apron'],{accC:{headdress:'#a5434d'}}),
  frilly('차이나','china','#4a4552','frillskirt',['flowerpins','apron']),frilly('큰 리본','gothic','#a9bcec','tierskirt',['bigbow','apron'],{color4:'#4b4a63'}),
  frilly('하우스','peter','#47486a','frillskirt',['headdress','apron'],{accC:{headdress:'#fbf1ec'}}),frilly('빅토리안','gothic','#7c3b48','tierskirt',['headdress','apron'],{accC:{headdress:'#7c3b48'}}),
  suited('집사','tailcoat',['bowtie'],{accC:{bowtie:'#45414c'}}),suited('집사 조끼','waistcoat',['bowtie'],{accC:{bowtie:'#45414c'}}),
  suited('연미복','tailcoat',['jabot','pocketwatch']),suited('웨이터','waistcoat',['bowtie','waistapron','towel'],{accC:{bowtie:'#45414c'}})]],
 ['Y2K',[
  wearing('파스텔','pastelhood','#f9b3ca',{bottom:'decoskirt',color2:'#f59cbd',sock:'frillsocks',color4:'#fdeeee',shoe:'platform',color6:'#f7a8bd',acc:['stickers']}),wearing('비비드','vividhood','#fbdf87',{bottom:'decoskirt',color2:'#f59cbd',sock:'stripesocks',color4:'#a6c4ec',shoe:'sneakers',color6:'#b7a8e2',acc:['starpin']}),
  wearing('하라주쿠','harajuku','#f7a8c4',{sock:'legwarmer',color4:'#fbdfe4',shoe:'platform',color6:'#f7a8bd',acc:['twinbows'],accC:{twinbows:'#a6c4ec'}}),wearing('스위트','sweetapron','#f8a9c2',{sock:'frillsocks',color4:'#fdeeee',shoe:'platform',color6:'#f7a8bd',acc:['angelwings','heartpin']}),
  wearing('로우 진','sleevetop','#a9a6dc',{bottom:'cargo',color2:'#aaa5cc',shoe:'sneakers',color6:'#b7a8e2',acc:['heartbelt']}),wearing('테크웨어','blockhood','#f3eff6',{outer:'hoodvest',color3:'#4f4859',bottom:'panelcargo',color2:'#4f4859',shoe:'boots',color6:'#524a5b'}),
  wearing('갸루','hearttop','#4b4554',{outer:'leopard',color3:'#e6b27c',bottom:'slacks',color2:'#4f4859',shoe:'boots',color6:'#524a5b',acc:['heartbelt']}),wearing('스포티','sportzip','#544d62',{bottom:'cargo',color2:'#8596c4',shoe:'sneakers',color6:'#544d62'}),
  wearing('리본 프릴','ribbondress','#fbc6d6',{sock:'frillsocks',color4:'#fdeeee',shoe:'platform',color6:'#f7a8bd',acc:['twinbows'],accC:{twinbows:'#ee7fa2'}}),wearing('세일러','pinksailor','#fdeef0',{sock:'frillsocks',color4:'#fdeeee',shoe:'platform',color6:'#f7a8bd',acc:['sidebows'],accC:{sidebows:'#ee7fa2'}}),
  wearing('클래식','classicdress','#fbeadb',{sock:'frillsocks',color4:'#fffaf6',shoe:'maryjane',acc:['ribbon'],accC:{ribbon:'#f5b8c6'}}),wearing('레이어드','capeknit','#fdeee4',{bottom:'darktier',color2:'#524c66',sock:'legwarmer',color4:'#fdeee4',shoe:'maryjane',acc:['bowchoker']}),
  wearing('스트랩','straptop','#4b4554',{bottom:'hotpants',color2:'#7d6b9c',sock:'garter',color4:'#544c5c',shoe:'longboots',color6:'#524a5b'}),wearing('병약','tee','#4b4554',{outer:'blockcardi',color3:'#fbeee6',bottom:'slacks',color2:'#45404c',shoe:'maryjane',acc:['cross','bandaid']}),
  wearing('다크 프릴','darkfrill','#6b5784',{sock:'stocking',color4:'#45404c',shoe:'maryjane',acc:['crossbag'],accC:{crossbag:'#4a3f58'}}),wearing('언더','openhood','#564c60',{bottom:'darktier',color2:'#4b4554',sock:'garter',color4:'#544c5c',shoe:'longboots',color6:'#524a5b',acc:['heartchain']}),
  jerseyMaid('저지','#5a4566','#efe2f7','#54405f'),jerseyMaid('핑크 저지','#e58fae','#fff3f6','#d9708f'),jerseyMaid('블루 저지','#5b74b5','#eef3ff','#47609f'),jerseyMaid('블랙 저지','#45414c','#fbf4f0','#45414c')]]];
const FACES=[['open','기본',''],['smile','웃음','happy','smile'],['close','눈 감기','sleep','cat'],['wow','놀람','wide','o'],['squint','질끈','squeeze','smile'],['wink','윙크','wink','smile'],['sad','시무룩','dot','sad'],['angry','화남','angry'],['cry','울음','cry','cry']];
const arm=(k,fwd,up)=>{const s=k==='L'?1:-1;return[['upper_arm'+k,[0,1,0],s*fwd],['upper_arm'+k,[1,0,0],-up]]};
const POSES=[
  ['front','정면',{}],
  ['wave','손 흔들기',{b:arm('L',.6,.95),h:.07,flap:1}],
  ['up','만세',{b:[...arm('L',.6,.95),...arm('R',.6,.95)],flap:1}],
  ['chin','꽃받침',{b:[...arm('L',1.62,.75),...arm('R',1.62,.75)],h:.1}],
  ['poke','볼 콕',{b:arm('L',1.1,1),h:-.13}],
  ['vee','브이',{b:arm('L',.75,.8),h:.09,rz:.04}],
  ['gyaru','갸루피스',{b:[...arm('R',.8,2),...arm('L',1.2,.5)],h:.16,rz:-.08,tip:[2.15,0,.55,.86]}],
  ['hug','꼭 안기',{b:[...arm('L',1.35,.2),...arm('R',1.35,.2)],h:.06}],
  ['tilt','갸웃',{rz:.05,h:.2}],
  ['lean','기대기',{rz:-.16,ry:.18,h:-.08}],
  ['jump','점프',{y:.3,rz:.08,b:[...arm('L',.6,.95),...arm('R',.6,.95),['thighL',[0,0,1],-.35],['thighR',[0,0,1],.35]],flap:1}],
  ['fists','볼 주먹',{b:[...arm('L',1.25,1),...arm('R',1.25,1)],h:-.1}],
  ['shy','입 가리기',{b:[...arm('L',2.05,.62),...arm('R',2.05,.62)],p:.1}],
  ['paw','냥펀치',{b:[...arm('L',1.2,1.15),...arm('R',1.2,.25)],h:-.16,rz:-.04}],
  ['cheek','볼 맞대기',{rz:-.2,ry:.1,h:-.12,b:[...arm('L',1.3,.35),...arm('R',1.3,.35)]}],
  ['bow','인사',{low:.06,rx:.42,z:-.12,b:[...arm('L',1.4,-.1),...arm('R',1.4,-.1)]}],
  ['sit','앉기',{y:-.09,low:.13,m:{thighL:[-.01,.01,.17,1.35,.84],thighR:[.01,.01,.17,1.35,.84]},b:[['thighL',[1,0,0],-1.42],['thighR',[1,0,0],-1.42],['thighL',[0,1,0],-.34],['thighR',[0,1,0],.34],...arm('L',.75,-.05),...arm('R',.75,-.05)]}],
  ['kick','한 발 들기',{rz:-.17,low:.05,b:[...arm('L',.4,.9),...arm('R',.4,.7),['thighL',[0,0,1],.95]],h:.16}],
  ['sky','올려다보기',{p:-.34,b:[...arm('L',1.5,.05),...arm('R',1.5,.05)]}],
  ['peek','빼꼼',{rz:-.3,ry:-.15,low:.08,h:.1,b:arm('L',.9,.8)}],
  ['run','달리기',{ry:.6,rx:.1,y:.05,b:[...arm('L',1.2,.45),...arm('R',-.5,.2),['thighL',[1,0,0],.75],['thighR',[1,0,0],-.75]],m:{thighL:[0,.02,-.1,1.25,1],thighR:[0,.02,.1,1.25,1]}}],
  ['side','옆모습',{ry:.75}],
  ['back','뒤돌기',{ry:Math.PI*.86}]];
const beat1=(t,n=1)=>Math.sin(t*n*Math.PI*2),hop=t=>Math.abs(Math.sin(t*Math.PI*2)),swap=t=>{const s=beat1(t);return Math.sign(s)*Math.abs(s)**.55};
const DANCES=[
  ['groove','둠칫둠칫',t=>{const s=swap(t),d=hop(t);return{x:s*.06,rz:-s*.09,sq:.05-.09*d,h:s*.12,b:[...arm('L',1.1,.45+.55*s),...arm('R',1.1,.45-.55*s)]}}],
  ['sway','살랑살랑',t=>{const s=beat1(t/2+.06),u=beat1(t/2);return{x:u*.09,ry:u*.3,rz:-u*.1,sq:-.03*hop(t/2),h:-s*.16,b:[...arm('L',.5+.7*s,.35-.2*s),...arm('R',.5-.7*s,.35+.2*s)]}}],
  ['cheer','만세춤',t=>{const s=beat1(t/2),d=hop(t);return{rz:-s*.13,y:.05*d,sq:.03-.05*d,h:-s*.1,b:[...arm('L',.4,.95+.3*s),...arm('R',.4,.95-.3*s)]}}],
  ['jumpy','콩콩 점프',t=>{const d=hop(t);return{y:.24*d,sq:.09*(1-d)**3-.05*d,b:[...arm('L',.6,-.2+1.15*d),...arm('R',.6,-.2+1.15*d),['thighL',[0,0,1],.35*d],['thighR',[0,0,1],-.35*d]]}}],
  ['waddle','뒤뚱뒤뚱',t=>{const s=swap(t/2);return{x:s*.05,rz:-s*.17,ry:s*.12,y:.03*hop(t/2),h:s*.1,b:[...arm('L',.1,-.05+.3*s),...arm('R',.1,-.05-.3*s),['thighL',[0,0,1],Math.max(0,-s)*.35],['thighR',[0,0,1],-Math.max(0,s)*.35]]}}],
  ['twirl','빙글빙글',t=>{const u=(t/4)%1,e=u<.5?0:(1-Math.cos((u-.5)*2*Math.PI))/2,s=beat1(t);return{ry:e*Math.PI*2,rz:u<.5?-s*.08:0,y:.06*hop(t),sq:.03-.05*hop(t),b:[...arm('L',.3,.55+.2*s),...arm('R',.3,.55-.2*s)]}}]];
const BEAT=.52,moveOf=(p,t=0)=>{const d=DANCES.find(o=>o[0]===p);return d?d[2](t):POSES.find(o=>o[0]===p)[2]};
const smooth=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
const BENT=['head','upper_armL','upper_armR','thighL','thighR'];

const store={},files={};
const gltf=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder);gltf.register(p=>{p.textureLoader=new THREE.TextureLoader(p.options.manager);return{name:'plain-images'}});
const fetchOnce=(k,run)=>files[k]??=run().then(v=>store[k]=v).catch(e=>{delete files[k];throw e});
const PACK=null,loadGlb=k=>fetchOnce(k,()=>(PACK?fetchOnce('#'+PACK[k][0],()=>fetch(MODELS+'pack/'+PACK[k][0]+'.glb').then(r=>r.arrayBuffer())).then(b=>gltf.parseAsync(b.slice(PACK[k][1],PACK[k][1]+PACK[k][2]),'')):gltf.loadAsync(MODELS+k+'.glb')).then(g=>g.scene));
const loadArt=k=>fetchOnce(k,()=>new THREE.TextureLoader().loadAsync(MODELS+'faces/'+k+'.png').then(t=>{t.flipY=false;t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t}));
const loadFaces=()=>Promise.all([...EYES.map(e=>e[0]),...FACES.map(f=>f[2]).filter(Boolean),'tears','fume'].map(e=>loadArt('eyes_'+e)).concat(FACES.map(f=>f[3]).filter(Boolean).map(m=>loadArt('mouth_'+m))));
const bottomOf=d=>ONEPIECE.includes(d.top)?'none':d.bottom;
const FIXED={jester:'#5b4a86',armor:'#efe6e4',vividhood:'#fbdf87',pastelhood:'#f9b3ca',harajuku:'#f7a8c4',decoskirt:'#f59cbd',sweetapron:'#f8a9c2',pinksailor:'#fdeef0',classicdress:'#fbeadb',sari:'#f3c659',melon:'#e8505c',treedress:'#4c7a52',giftbox:'#c43f4c',belldress:'#f3c659',circuscoat:'#3f4a7c'},SHIFT=['evening','china','wetsuit','witch','darktier','asymdress'];
const LAYERS={top:['color','pattern'],outer:['color3','pattern3'],bottom:['color2','pattern2'],sock:['color4','pattern4'],glove:['color5','pattern5'],shoe:['color6','pattern6']},wornOf=(d,k)=>k==='bottom'?bottomOf(d):d[k]||'none';
const UNDER_OPEN=['none','vest','corset','waistcoat','tacvest'],FITTED=['headdress','bonnet','veil','bridal',...WIGS],MASKS=['sleepmask','eyepatch','medpatch','heartpatch','piratepatch','rosepatch','medmask','foxmask','lacemask','gasmask','sportgoggles','snorkel','halfrims','glasses','heartglasses','starglasses','sunglasses','pixelglasses'],BASE_Z=[.035,.035,.034,.032,.03,.027,.024,.02,.015,.01,.004,-.003,-.011,-.019,-.029,-.039,-.05,-.062,-.076,-.09,-.107,-.124,-.144,-.166,-.191,-.22,-.254];
const UNDER={none:0,vest:0,corset:'corset',cape:0,vampcape:0,furcape:0,waistcoat:0,bolero:.24,tacvest:0,viking:0,labcoat:0,pirate:0,princoat:0,robe:0,hoodvest:0};
const EARS_AT={x:.59,y:.85,top:1.44};
const accFile=a=>`accessories/${ACCS.find(x=>x[0]===a)[2]}_${a}`;
const fileOf=(d,x)=>x==='shirt'&&d.sleeve==='roll'?'shirtroll':x;
const hoodOf=d=>d.acc.find(a=>slotIs(a)==='hood'),slotIs=a=>ACCS.find(x=>x[0]===a)[2];
const collared=d=>d.top==='sailor'&&['cardigan','vest','vneck'].includes(d.outer);
const needs=d=>['characters/'+d.animal,...Object.keys(LAYERS).map(k=>wornOf(d,k)).filter(x=>x!=='none').map(x=>'clothes/'+fileOf(d,x)),...collared(d)?['clothes/sailorcollar']:[],...hoodOf(d)?['hoods/'+d.animal]:[],...d.acc.filter(a=>!HOOD_BARE.includes(a)).map(accFile)];
const ready=d=>needs(d).every(k=>store[k]);
const fetchDoll=d=>Promise.all(needs(d).map(loadGlb));

const sizes={};
const SPOTS=[[-.5,.68,.15],[-.86,.36,0],[.68,.62,0],[.9,.26,-.15],[-.74,-.3,.1],[.74,-.3,.25]];
const ARCS=['headdress','bonnet','bunnyband','catband','devilband','halo','heartband','antlerband'];
const HOODED=['hoodie','crophood','blockhood','openhood','hoodvest','hoodzip','duffle','windbreaker'],MOVES=['bandaid','stickers'],RIMS=['sleepmask','glasses','halfrims','heartglasses','starglasses','sunglasses','pixelglasses'],RAISE=.56,ZERO=[0,0],movedBy=q=>q&&(q[0]||q[1]);
const reined=(a,[x,y])=>{const[u,d,t]=a==='stickers'?[.45,.35,.35]:[1.5,.9,1];return[Math.max(-u,Math.min(u,x)),Math.max(-d,Math.min(t,y))]};
function seatAt(z,x,y,r=0){
  const ray=new THREE.Raycaster(),d=V(Math.sin(x)*Math.cos(y),Math.sin(y),Math.cos(x)*Math.cos(y));ray.set(V(0,z.eyeY,z.deep).addScaledVector(d,3),d.clone().negate());const h=ray.intersectObjects(z.skin,false)[0];if(!h)return null;
  const n=h.face.normal.clone();if(n.dot(d)<0)n.negate();n.lerp(d,.3).normalize();const u=V(0,1,0).cross(n).normalize(),w=n.clone().cross(u);return new THREE.Matrix4().makeBasis(u,w,n).multiply(new THREE.Matrix4().makeRotationZ(r)).setPosition(h.point);
}
function mould(a,o,z,q=ZERO){
  const spots=a==='stickers'&&SPOTS.map(([x,y,r])=>seatAt(z,x+q[0],y+q[1],r));
  const p=V(),n=V(),kept=movedBy(q)?{}:z.kept[a]??={};
  o.traverse(m=>{if(!m.isMesh)return;const id=m.geometry.uuid;if(kept[id]){m.geometry=kept[id];return}const g=kept[id]=m.geometry=m.geometry.clone(),P=g.attributes.position=g.attributes.position.clone(),N=g.attributes.normal=g.attributes.normal.clone();
    for(let i=0;i<P.count;i++){p.fromBufferAttribute(P,i);
      if(a==='stickers'){const c=Math.round(p.x/.17),r=Math.round(-p.y/.17),w=spots[c+r*3];if(!w){P.setXYZ(i,0,.9,0);continue}p.x-=c*.17;p.y+=r*.17;p.multiplyScalar(1.35);p.applyMatrix4(w);n.fromBufferAttribute(N,i).transformDirection(w);N.setXYZ(i,n.x,n.y,n.z)}
      else{const y=p.y-.86,t=Math.atan2(y,p.x),q=Math.hypot(p.x,y),f=Math.min(PI+.8,Math.max(0,(t<-PI/2?t+2*PI:t)+.4))*32/(PI+.8),k=Math.min(31,Math.floor(f)),u=f-k,R=z.arc[k]+(z.arc[k+1]-z.arc[k])*u,s=q+R-.585;p.x=Math.cos(t)*s;p.y=EARS_AT.y+Math.sin(t)*s;p.z+=z.lean[k]+(z.lean[k+1]-z.lean[k])*u}
      P.setXYZ(i,p.x,p.y,p.z)}
    g.boundingBox=g.boundingSphere=null});
}
function phones(a,o,z){
  const kept=z.kept[a]??={},p=V();
  o.traverse(m=>{if(!m.isMesh)return;const id=m.geometry.uuid;if(kept[id]){m.geometry=kept[id];return}const g=kept[id]=m.geometry=m.geometry.clone(),P=g.attributes.position=g.attributes.position.clone();
    for(let i=0;i<P.count;i++){p.fromBufferAttribute(P,i);const x=p.x*z.fit[0],y=(p.y-EARS_AT.y)*z.fit[1],t=Math.atan2(y,x),r=Math.hypot(x,y),f=Math.min(PI+.8,Math.max(0,(t<-PI/2?t+2*PI:t)+.4))*32/(PI+.8),k=Math.min(31,Math.floor(f)),u=f-k,at=l=>l[k]+(l[k+1]-l[k])*u,e=Math.min(1,Math.max(0,(Math.min(f,32-f)*(PI+.8)/32-.5)/.5)),s=r+(at(z.loop)+.05+Math.max(-.02,Math.min(.02,r-at(z.rim)-.05))-r)*e;P.setXYZ(i,Math.cos(t)*s/z.fit[0],EARS_AT.y+Math.sin(t)*s/z.fit[1],p.z+at(z.tilt)-z.deep*.6)}
    g.deleteAttribute('normal');g.computeVertexNormals()});
}
const PUFF={rainbowwig:.17,bombwig:.13,bananawig:.075};
function clasp(a,o,z,gap){
  const seat=seatAt(z,.6,.68);if(!seat)return;const kept=z.kept[a+gap]??={},N=9,R=.13,n=V().setFromMatrixColumn(seat,2),ray=new THREE.Raycaster();
  if(!z.pinned){const l=[...Array(N*N)].map((_,i)=>{const p=V((i%N/(N-1)*2-1)*R,(Math.floor(i/N)/(N-1)*2-1)*R,0).applyMatrix4(seat);ray.set(p.addScaledVector(n,.5),n.clone().negate());const h=ray.intersectObjects(z.solid,false)[0];return h?Math.max(-.07,Math.min(.12,.5-h.distance)):0}),at=(x,y)=>l[Math.max(0,Math.min(N-1,y))*N+Math.max(0,Math.min(N-1,x))];z.pinned=l.map((h,i)=>{const x=i%N,y=Math.floor(i/N);return Math.max(h,(at(x-1,y)+at(x+1,y)+at(x,y-1)+at(x,y+1))/4)})}
  const p=V(),G=(q,w)=>z.pinned[w*N+q],on=t=>Math.max(0,Math.min(N-1.001,(t/R+1)/2*(N-1)));o.traverse(m=>{if(!m.isMesh)return;const id=m.geometry.uuid;if(kept[id]){m.geometry=kept[id];return}const g=kept[id]=m.geometry=m.geometry.clone(),P=g.attributes.position=g.attributes.position.clone();
    for(let i=0;i<P.count;i++){p.fromBufferAttribute(P,i);const x=on(p.x),y=on(p.y),k=Math.floor(x),l=Math.floor(y),u=x-k,v=y-l;p.z+=(G(k,l)*(1-u)+G(k+1,l)*u)*(1-v)+(G(k,l+1)*(1-u)+G(k+1,l+1)*u)*v+gap;p.applyMatrix4(seat);P.setXYZ(i,p.x,p.y,p.z)}
    g.deleteAttribute('normal');g.computeVertexNormals();g.boundingBox=g.boundingSphere=null});
}
function raise(list,z,at){
  const O=V(0,z.eyeY-at.y,z.deep-at.z),turn=new THREE.Matrix4().makeRotationX(-RAISE),p=V(),d=V(),ray=new THREE.Raycaster(),eye=V(0,z.eyeY,z.deep),out=V(0,Math.sin(RAISE),Math.cos(RAISE)),all=list.reduce((n,P)=>n+P.count,0),step=Math.max(1,Math.floor(all/500));let gap=9;
  for(const P of list)for(let i=0;i<P.count;i++){p.fromBufferAttribute(P,i).sub(O).applyMatrix4(turn);if(i%step===0&&Math.abs(p.x)<.36){d.copy(p).normalize();ray.set(eye.clone().addScaledVector(d,3),d.clone().negate());const h=ray.intersectObjects(z.skin,false)[0];if(h)gap=Math.min(gap,(p.length()-3+h.distance)/Math.max(.4,d.dot(out)))}p.add(O);P.setXYZ(i,p.x,p.y,p.z)}
  if(gap<9)for(const P of list)for(let i=0;i<P.count;i++){p.fromBufferAttribute(P,i).addScaledVector(out,.008-gap);P.setXYZ(i,p.x,p.y,p.z)}
}
function bandOf(z,at){
  return z.band??=(()=>{
    const y=at.y+.012,ray=new THREE.Raycaster(),n=72,row=[],hit=(t,h)=>{const u=V(Math.sin(t),0,Math.cos(t));ray.set(V(0,h,z.deep).addScaledVector(u,3),u.clone().negate());const q=ray.intersectObjects(z.face,false)[0];return q?3-q.distance:null};
    let from=.4;while(from<1.4){const q=hit(from,y);if(q&&Math.sin(from)*q>.425)break;from+=.02}
    for(let i=0;i<=n;i++){const t=from+(2*PI-2*from)*i/n;row.push([t,...[.026,-.026].map((h,k)=>hit(t,y+h)??row.at(-1)?.[k+1]??z.wide)])}
    const soft=row.map(([t],i)=>[t,...[1,2].map(k=>{let s=0,c=0;for(let j=-3;j<=3;j++){const q=row[Math.min(n,Math.max(0,i+j))];s+=q[k];c++}return Math.max(row[i][k],s/c)})]);
    const P=[],I=[],m=12;soft.forEach(([t,a,b],i)=>{const u=V(Math.sin(t),0,Math.cos(t)),top=V(0,.026,z.deep-at.z).addScaledVector(u,a),low=V(0,-.026,z.deep-at.z).addScaledVector(u,b),up=top.clone().sub(low).normalize(),out=u.clone().addScaledVector(up,-u.dot(up)).normalize(),c=top.add(low).multiplyScalar(.5).addScaledVector(out,.006);c.y+=.012;
      for(let k=0;k<m;k++){const w=k/m*2*PI,x=Math.cos(w),q=Math.sin(w),v=c.clone().addScaledVector(up,Math.sign(q)*Math.abs(q)**.6*.031).addScaledVector(out,Math.sign(x)*Math.abs(x)**.6*.013);P.push(v.x,v.y,v.z);if(i<n){const e=i*m+k,f=i*m+(k+1)%m;I.push(e,e+m,f,f,e+m,f+m)}}});
    const g=new THREE.BufferGeometry().setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();return g;
  })();
}
const TURN=2*Math.PI,ROPE={k:0,w:.011,t:.0095,h:0},PATCH=[{...ROPE,way:[[.46,.045],[.62,.052],[1.2,.1],[1.9,.135],[TURN-1.9,.15],[TURN-1.1,.14],[TURN-.4,.088],[TURN,.055],[TURN+.22,.042]]},{...ROPE,way:[[.46,-.04],[.62,-.048],[1.2,-.095],[1.9,-.13],[TURN-1.9,-.135],[TURN-1.1,-.13],[TURN-.62,-.108],[TURN-.36,-.09],[TURN-.17,-.054],[TURN,-.037],[TURN+.22,-.03]]}],STRAPS={eyepatch:PATCH,medpatch:PATCH,heartpatch:PATCH,piratepatch:PATCH,rosepatch:PATCH,sleepmask:{h:.018,k:0,w:.02,t:.011,from:.29},medmask:{h:-.1,k:0,w:.013,t:.01,from:.2,back:-.22},gasmask:{h:-.07,k:0,w:.018,t:.011,from:.19,back:-.2}};
const glide=(l,t)=>{let i=1;while(i<l.length-1&&t>l[i][0])i++;const a=l[Math.max(0,i-2)],b=l[i-1],c=l[i],d=l[Math.min(l.length-1,i+1)],g=c[0]-b[0],u=(t-b[0])/g,m=(c[1]-a[1])/(c[0]-a[0])*g,n=(d[1]-b[1])/(d[0]-b[0])*g;return(2*u**3-3*u*u+1)*b[1]+(u**3-2*u*u+u)*m+(3*u*u-2*u**3)*c[1]+(u**3-u*u)*n};
function strapOf(z,at,{h:h0,k,w,t:thick,from:x0=0,back=0,way},up){
  const h=way?t=>glide(way,t)+at.y-z.eyeY:()=>h0,n=120,m=12,ray=new THREE.Raycaster(),X=V(1,k,0).normalize(),O=V(0,z.eyeY,z.deep),ease=c=>{const v=Math.min(1,Math.max(0,(c+.5)/1.05));return v*v*(3-2*v)};
  const frame=t=>{const c=Math.cos(t),e=ease(c),a=up?RAISE*e:back*(1-e),F=V(0,Math.sin(a),Math.cos(a)),N=F.clone().cross(X).normalize();return[X.clone().multiplyScalar(Math.sin(t)).addScaledVector(F,c).normalize(),N]};
  const reach=(t,s)=>{const[u,N]=frame(t),b=O.clone().addScaledVector(N,h(t)+s);ray.set(b.addScaledVector(u,3),u.clone().negate());const q=ray.intersectObjects(z.face,false)[0];return q?3-q.distance:null};
  let from=0;if(x0)while(from<1.3&&Math.sin(from)*(reach(from,0)??0)<x0)from+=.02;
  const loop=!x0&&!way,row=[],[start,stop]=way?[way[0][0],way.at(-1)[0]]:[from,2*PI-from];for(let i=0;i<=n;i++){const t=start+(stop-start)*i/n;row.push([t,...[w,-w].map((s,j)=>reach(t,s)??row.at(-1)?.[j+1]??z.wide)])}
  const pick=i=>row[loop?(i+n)%n:Math.min(n,Math.max(0,i))],soft=row.map(([t],i)=>[t,...[1,2].map(j=>{let a=0,b=0;for(let q=-4;q<=4;q++){const g=5-Math.abs(q);a+=pick(i+q)[j]*g;b+=g}return Math.max(pick(i)[j],a/b)})]),even=soft.map(([t],i)=>[t,...[1,2].map(j=>{let a=0;for(let q=-2;q<=2;q++)a+=soft[loop?(i+q+n)%n:Math.min(n,Math.max(0,i+q))][j];return Math.max(a/5,soft[i][j]-.004)})]);
  const P=[],I=[];even.forEach(([t,a,b],i)=>{const[u,N]=frame(t),base=O.clone().addScaledVector(N,h(t)),top=base.clone().addScaledVector(N,w).addScaledVector(u,a),low=base.addScaledVector(N,-w).addScaledVector(u,b),rise=top.clone().sub(low).normalize(),out=u.clone().addScaledVector(rise,-u.dot(rise)).normalize(),c=top.add(low).multiplyScalar(.5).addScaledVector(out,thick*.6).sub(at);
    for(let j=0;j<m;j++){const g=j/m*2*PI,x=Math.cos(g),y=Math.sin(g),v=c.clone().addScaledVector(rise,Math.sign(y)*Math.abs(y)**.7*w).addScaledVector(out,Math.sign(x)*Math.abs(x)**.7*thick);P.push(v.x,v.y,v.z);if(i<n){const e=i*m+j,f=i*m+(j+1)%m;I.push(e,e+m,f,f,e+m,f+m)}}});
  const g=new THREE.BufferGeometry().setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();return g;
}
function unstrap(g){
  const P=g.attributes.position,I=g.index?[...g.index.array]:[...Array(P.count).keys()],up=[...Array(P.count).keys()],root=i=>{while(up[i]!==i)i=up[i]=up[up[i]];return i},seen=new Map();
  for(let i=0;i<P.count;i++){const k=[P.getX(i),P.getY(i),P.getZ(i)].map(v=>Math.round(v*5000)).join();seen.has(k)?up[root(i)]=root(seen.get(k)):seen.set(k,i)}
  for(let i=0;i<I.length;i+=3){up[root(I[i])]=root(I[i+1]);up[root(I[i+1])]=root(I[i+2])}
  const wide=new Set();for(let i=0;i<P.count;i++)if(P.getX(i)<-.48)wide.add(root(i));
  if(wide.size)g.setIndex(I.filter((_,i)=>!wide.has(root(I[i-i%3]))));return wide.size>0;
}
function graft(g,t){
  const P=g.attributes.position,Q=t.attributes.position,n=P.count,l=new Float32Array((n+Q.count)*3);for(let i=0;i<n;i++)l.set([P.getX(i),P.getY(i),P.getZ(i)],i*3);l.set(Q.array,n*3);
  for(const k in g.attributes)g.deleteAttribute(k);g.setAttribute('position',new THREE.Float32BufferAttribute(l,3));g.setIndex([...g.index.array,...[...t.index.array].map(i=>i+n)]);
}
function sleek(g,times){
  const P=g.attributes.position,N=g.attributes.normal,I=g.index?g.index.array:[...Array(P.count).keys()],ids=new Map(),of=[],near=[];
  for(let i=0;i<P.count;i++){const k=[P.getX(i),P.getY(i),P.getZ(i)].map(v=>Math.round(v*5000)).join();if(!ids.has(k)){ids.set(k,near.length);near.push(new Set())}of.push(ids.get(k))}
  for(let i=0;i<I.length;i+=3){const t=[of[I[i]],of[I[i+1]],of[I[i+2]]];for(const x of t)for(const y of t)near[x].add(y)}
  let L=near.map(()=>V());for(let i=0;i<P.count;i++)L[of[i]].add(V().fromBufferAttribute(N,i));L.forEach(v=>v.normalize());
  while(times--)L=L.map((v,i)=>{const w=V();for(const q of near[i])if(L[q].dot(v)>.8)w.add(L[q]);return w.lengthSq()?w.normalize():v});
  for(let i=0;i<P.count;i++)N.setXYZ(i,...L[of[i]].toArray());
}
const curve=(l,u)=>{const i=Math.floor(u),f=u-i,q=k=>l(k),w=[(1-f)**3/6,(3*f**3-6*f*f+4)/6,(-3*f**3+3*f*f+3*f+1)/6,f**3/6];return w[0]*q(i-1)+w[1]*q(i)+w[2]*q(i+1)+w[3]*q(i+2)};
function maskOn(a,o,z,d,up){
  const kept=z.kept[a+(up?'^':'')]??={},at=store['characters/'+d].getObjectByName('attach_face').getWorldPosition(V()),full=['medmask','gasmask'].includes(a),nx=14,ny=13,sx=.04,sy=.06,y0=-.36,ray=new THREE.Raycaster();
  const map=z[full?'mapF':'mapS']??=(()=>{const m=[];for(let j=0;j<ny;j++){let last=0,fall=0;for(let i=0;i<nx;i++){ray.set(V(at.x+i*sx,at.y+y0+j*sy,3),V(0,0,-1));const h=ray.intersectObjects(full?z.face:z.skin,false)[0];if(h&&h.point.z-at.z>-.45){const v=h.point.z-at.z;fall=i?last-v:0;last=v}else last-=Math.max(.03,fall);m.push(last)}}return full?m.map((v,k)=>{const i=k%nx,j=(k-i)/nx;let s=0,n=0;for(let q=-3;q<=3;q++)for(let r=-3;r<=3;r++){const x=Math.abs(i+q),y=j+r;if(x<nx&&y>=0&&y<ny){s+=m[y*nx+x];n++}}return Math.max(v,s/n)}):m})();
  const look=(x,y)=>{const u=Math.min(nx-1.001,Math.abs(x)/sx),v=Math.min(ny-1.001,Math.max(0,(y-y0)/sy));return curve(q=>curve(p=>map[Math.max(0,Math.min(ny-1,q))*nx+Math.min(nx-1,Math.abs(p))],u),v)};
  const made=[],tied=[];o.traverse(m=>{if(!m.isMesh)return;const id=m.geometry.uuid;if(kept[id]){m.geometry=kept[id];return}const g=kept[id]=m.geometry=m.geometry.clone(),P=g.attributes.position=g.attributes.position.clone();made.push(g);if(STRAPS[a]&&unstrap(g))tied.push(g);for(let i=0;i<P.count;i++){const x=P.getX(i),b=curve(k=>BASE_Z[Math.min(26,Math.abs(k))],Math.min(25.999,Math.abs(x)/.02)),y=P.getY(i)+(full?.035:0);P.setY(i,y);P.setZ(i,P.getZ(i)-b+(full?.034:.022)+look(x,y))}});if(up&&made.length)raise(made.map(g=>g.attributes.position),z,at);tied.forEach(g=>[].concat(STRAPS[a]).forEach(q=>graft(g,strapOf(z,at,q,up))));made.forEach(g=>{g.deleteAttribute('normal');g.computeVertexNormals();if(STRAPS[a]||a==='lacemask'||a==='foxmask')sleek(g,16);g.boundingBox=g.boundingSphere=null});
}
const MARKS=[['mole','눈물점','#4a3330',.05,[.42,-.16]],['freckles','주근깨','#a8694a',.17,[.36,-.2],1],['blush','홍조','#ff8f98',.2,[.44,-.24],1],['shade','얼굴 그늘','#85757d',1,[0,0],1],['scar','흉터','#b4605c',.24,[.4,-.12]],['longscar','세로 흉터','#b4605c',.46,[.4,-.02],0,1],['crossscar','십자 흉터','#b4605c',.22,[.42,-.2]],['stitch','꿰맨 자국','#5a3f3c',.19,[.42,-.18]],['tear','눈물','#6fbdf2',.17,[.4,-.24]],['heart','하트','#ef5a72',.12,[.44,-.2]],['star','별','#ffc93d',.13,[.44,-.2]],['moon','달','#f3c85c',.12,[.44,-.2]],['bolt','번개','#ffc93d',.14,[.44,-.16]],['flower','꽃','#f7a9b8',.14,[.44,-.2]],['paw','발바닥','#6d4a4a',.13,[.44,-.2]],['snow','눈꽃','#8fbdf0',.14,[.44,-.2]],['barcode','바코드','#3d3842',.13,[.44,-.22]],['tattoo','덩굴 문신','#4b4450',.2,[.46,-.08]],['stache','기본 수염','#4a3228',.4,[0,-.245],0,0,1],['fullstache','풍성 수염','#4a3228',.5,[0,-.305],0,0,1],['curlstache','말린 수염','#4a3228',.42,[0,-.215],0,0,1],['gullstache','갈매기 수염','#4a3228',.44,[0,-.228],0,0,1],['wavestache','물결 수염','#4a3228',.48,[0,-.245],0,0,1],['goatee','염소 수염','#4a3228',.17,[0,-.62],0,1,1],['beard','턱수염','#4a3228',1,[0,-.45],0,1,2],['fullbeard','풍성 턱수염','#4a3228',1,[0,-.45],0,1,2],['sideburns','구레나룻','#4a3228',1,[0,-.45],0,1,2],['chinbeard','짧은 턱수염','#4a3228',.18,[0,-.6],0,1,1]],markOf=k=>MARKS.find(x=>x[0]===k),markTex={};
const HAIR={
  stache:'M-1,-8C8,-22 28,-20 36,-5C42,6 52,6 60,-9C62,12 44,23 26,20C14,18 6,12 -1,8Z',
  fullstache:'M-1,-16C10,-32 34,-32 42,-13C46,-4 54,-3 61,-12C65,12 54,32 32,32C16,32 6,24 -1,12Z',
  curlstache:'M0,-4C9,-5 15,-3 22,2C31,9 42,13 51,7C62,-1 60,-17 48,-18C38,-19 34,-7 42,-4C46,-3 49,-6 47,-9',
  gullstache:'M-1,-12C8,-17 16,-13 26,-8C38,-2 50,3 61,5C46,11 28,9 16,2C9,-2 5,-3 -1,-3Z',
  wavestache:'M-1,-8C6,-18 18,-17 26,-6C32,2 44,4 50,-6C52,-11 56,-14 60,-12C62,5 52,18 37,17C28,16 21,12 13,14C8,17 4,17 -1,14Z',
  goatee:'M-1,-38L30,-38Q36,-38 32,-30L4,48Q2,52 -1,52Z',
  chinbeard:'M-1,-22L44,-22Q52,-22 50,-12C44,18 22,32 -1,32Z',
  beard:'M-1,2C24,2 46,-12 61,-54C64,4 38,48 -1,50Z',
  fullbeard:'M-1,-25C4,-27 8,-28 14,-26C32,-22 50,-32 61,-58C64,-30 60,-8 52,8L48,6L44,24L38,20L32,40L25,35L18,52L11,46L-1,62Z',
  sideburns:'M61,-54L38,-42C38,-16 30,16 12,40C40,40 62,0 61,-54Z'};
const barred=(a,k)=>k==='curlstache'&&['cat','rabbit','dog','hamster','mouse'].includes(a),puffs={},drops={};
function puffOf(k){
  if(puffs[k])return puffs[k];const N=256,a=document.createElement('canvas');a.width=a.height=N;const g=a.getContext('2d',{willReadFrequently:true}),src=drawMark(k,'#fff');g.drawImage(src,0,0,N,N);
  const A=g.getImageData(0,0,N,N).data,big=markOf(k)[7]===2,wide=big?7:9;let f=new Float32Array(N*N);for(let i=0;i<N*N;i++)f[i]=A[i*4+3]/255;const base=f;
  for(let q=0;q<3;q++)for(const[u,v]of[[1,N],[N,1]]){const o=new Float32Array(N*N);for(let j=0;j<N;j++){let s=0;for(let i=-wide;i<N;i++){const p=i+wide,m=i-wide-1;if(p<N)s+=f[p*u+j*v];if(m>=0)s-=f[m*u+j*v];if(i>=0)o[i*u+j*v]=s/(2*wide+1)}}f=o}
  const out=g.createImageData(N,N),D=out.data,at=(x,y)=>{const i=Math.min(N-1,Math.max(0,y))*N+Math.min(N-1,Math.max(0,x));return f[i]*(1+.035*Math.sin(x*.55+Math.sin(y*.09)*3)*base[i])};
  for(let y=0;y<N;y++)for(let x=0;x<N;x++){const u=(at(x-1,y)-at(x+1,y))*11,v=(at(x,y+1)-at(x,y-1))*11,l=Math.hypot(u,v,1),i=(y*N+x)*4;D[i]=127.5+u/l*127.5;D[i+1]=127.5+v/l*127.5;D[i+2]=127.5+127.5/l;D[i+3]=255}
  g.putImageData(out,0,0);const t=new THREE.CanvasTexture(a);t.anisotropy=4;return puffs[k]=t;
}
function drawMark(k,color,small){
  const c=document.createElement('canvas');const X=markOf(k)[7]&&!small?4:1;c.width=c.height=128*X;const g=c.getContext('2d'),T=2*PI,L=(...p)=>{g.beginPath();p.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y))},dot=(x,y,r)=>{g.beginPath();g.arc(x,y,r,0,T);g.fill()};
  g.scale(X,X);g.fillStyle=g.strokeStyle=color;g.lineCap=g.lineJoin='round';
  if(HAIR[k]){const w=k==='curlstache'?7:3;g.lineWidth=w;for(const s of[1,-1]){g.save();g.translate(64,64);g.scale(s,1);const q=new Path2D(HAIR[k]);if(w<7)g.fill(q);g.stroke(q);g.restore()}return c}
  if(k==='mole')dot(64,64,46);
  if(k==='freckles')for(const[x,y,r]of[[30,52,8],[58,40,7],[88,50,8],[44,78,7],[74,80,8],[102,76,6]])dot(x,y,r);
  if(k==='blush'){const q=g.createRadialGradient(64,64,6,64,64,60);const h=new THREE.Color(color).getHexString();q.addColorStop(0,`#${h}cc`);q.addColorStop(.55,`#${h}88`);q.addColorStop(1,`#${h}00`);g.fillStyle=q;g.fillRect(0,0,128,128)}
  const cut=(a,b,w)=>{const[x,y]=a,[u,v]=b,n=Math.hypot(u-x,v-y),p=-(v-y)/n*w,q=(u-x)/n*w;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo((x+u)/2+p,(y+v)/2+q,u,v);g.quadraticCurveTo((x+u)/2-p,(y+v)/2-q,x,y);g.fill()};
  if(k==='scar')cut([84,8],[46,120],13);
  if(k==='longscar')cut([74,4],[56,124],7);
  if(k==='shade'){g.fillStyle='#fbe9e6';dot(64,64,56);g.save();g.beginPath();g.arc(64,64,56,0,T);g.clip();const q=g.createLinearGradient(0,8,0,90);q.addColorStop(0,color);q.addColorStop(1,`#${new THREE.Color(color).getHexString()}99`);g.fillStyle=q;g.beginPath();g.moveTo(0,0);g.lineTo(128,0);g.lineTo(128,74);g.bezierCurveTo(104,90,88,86,64,78);g.bezierCurveTo(40,86,24,90,0,74);g.fill();g.restore();g.fillStyle=g.strokeStyle='#3e2f2f';g.lineWidth=7;for(const x of[38,90]){L([x-15,62],[x+15,62]);g.stroke();g.beginPath();g.arc(x,63,10,0,PI);g.fill()}}
  if(k==='crossscar'){cut([20,24],[108,104],12);cut([106,22],[24,106],12)}
  if(k==='stitch'){g.lineWidth=8;g.beginPath();g.moveTo(8,70);g.quadraticCurveTo(64,48,120,66);g.stroke();for(const[x,y]of[[24,64],[48,58],[74,57],[100,61]]){L([x-3,y-19],[x+3,y+19]);g.stroke()}}
  if(k==='tear'){const h=new THREE.Color(color).getHexString(),q=g.createLinearGradient(0,4,0,124);q.addColorStop(0,`#${h}40`);q.addColorStop(.45,`#${h}b0`);q.addColorStop(1,`#${h}`);g.fillStyle=q;g.beginPath();g.moveTo(64,4);g.bezierCurveTo(70,40,98,62,98,90);g.arc(64,90,34,0,PI);g.bezierCurveTo(30,62,58,40,64,4);g.fill();g.fillStyle='#ffffff88';g.beginPath();g.ellipse(64,99,21,16,0,0,T);g.fill();g.fillStyle='#fff';g.beginPath();g.ellipse(50,82,6,11,.35,0,T);g.fill();dot(77,103,4)}
  if(k==='heart'){g.beginPath();g.moveTo(64,114);g.bezierCurveTo(-18,54,22,-8,64,34);g.bezierCurveTo(106,-8,146,54,64,114);g.fill()}
  if(k==='star'){g.lineWidth=12;L(...[...Array(10)].map((_,i)=>{const a=i*PI/5-PI/2,r=i%2?25:50;return[64+Math.cos(a)*r,68+Math.sin(a)*r]}));g.closePath();g.fill();g.stroke()}
  if(k==='moon'){g.beginPath();g.arc(62,64,50,.9,5.4);g.arc(86,58,40,4.75,1.55,true);g.fill()}
  if(k==='bolt'){g.lineWidth=7;L([76,8],[26,72],[58,72],[46,120],[102,50],[68,50]);g.closePath();g.fill();g.stroke()}
  if(k==='flower'){for(let i=0;i<5;i++){const a=i*T/5-PI/2;dot(64+Math.cos(a)*32,64+Math.sin(a)*32,25)}g.fillStyle='#ffe39a';dot(64,64,17)}
  if(k==='paw'){g.beginPath();g.ellipse(64,86,34,27,0,0,T);g.fill();for(const[x,y]of[[22,54],[48,28],[80,28],[106,54]]){g.beginPath();g.ellipse(x,y,13,17,0,0,T);g.fill()}}
  if(k==='snow'){g.lineWidth=9;for(let i=0;i<6;i++){const a=i*T/6+PI/2,p=(r,b=0)=>[64+Math.cos(a+b)*r,64+Math.sin(a+b)*r];L([64,64],p(56));g.stroke();L(p(50,.36),p(33),p(50,-.36));g.stroke()}}
  if(k==='barcode'){let x=14;for(const w of[8,4,10,4,4,8,4,12,4,6]){g.fillRect(x,26,w,62);x+=w+4.4}for(let i=0;i<7;i++)g.fillRect(17+i*14,96,7,9)}
  if(k==='tattoo'){g.lineWidth=8;g.beginPath();g.moveTo(24,120);g.bezierCurveTo(96,104,10,56,72,42);g.bezierCurveTo(110,34,104,6,84,12);g.stroke();for(const[x,y,a]of[[66,100,-.5],[34,82,.8],[34,54,-.6],[92,54,.7],[104,20,1.2]]){g.save();g.translate(x,y);g.rotate(a);g.beginPath();g.ellipse(0,0,15,7,0,0,T);g.fill();g.restore()}}
  return c;
}
const markSize=(d,k)=>{const v=d.markS?.[k]||0;return v<0?1+v*.6:1+v*1.6},markLow=(d,k)=>d.markU?.[k]??!!markOf(k)[6];
function feel(z){
  if(z.felt)return z.felt;const nx=171,ny=136,x0=-1.7,y0=-1.35,sx=3.4/(nx-1),sy=2.7/(ny-1),R=new Float32Array(nx*ny),O=V(0,z.eyeY,z.deep),v=[V(),V(),V()],n=V(),q=V(),d=V(),side=[V(),V(),V()];
  for(const o of z.face){const P=o.geometry.attributes.position,I=o.geometry.index,m=I?I.count:P.count;
    for(let i=0;i<m;i+=3){let a0=9,a1=-9,b0=9,b1=-9;for(let j=0;j<3;j++){const p=v[j].fromBufferAttribute(P,I?I.getX(i+j):i+j).sub(O),a=Math.atan2(p.x,p.z),b=Math.atan2(p.y,Math.hypot(p.x,p.z));a0=Math.min(a0,a);a1=Math.max(a1,a);b0=Math.min(b0,b);b1=Math.max(b1,b)}
      if(a1-a0>3||a1<x0||a0>-x0||b1<y0)continue;n.subVectors(v[1],v[0]).cross(q.subVectors(v[2],v[0]));const h=n.dot(v[0]);if(!h)continue;for(let j=0;j<3;j++)side[j].crossVectors(v[j],v[(j+1)%3]);
      const e=Math.sign(side[0].dot(v[2]));for(let y=Math.max(0,Math.floor((b0-y0)/sy)-1);y<=Math.min(ny-1,Math.ceil((b1-y0)/sy)+1);y++)for(let x=Math.max(0,Math.floor((a0-x0)/sx)-1);x<=Math.min(nx-1,Math.ceil((a1-x0)/sx)+1);x++){const t=x0+x*sx,b=y0+y*sy;d.set(Math.sin(t)*Math.cos(b),Math.sin(b),Math.cos(t)*Math.cos(b));if(side.some(s=>s.dot(d)*e<-1e-7))continue;const r=h/n.dot(d);if(r>0&&r<3&&r>R[y*nx+x])R[y*nx+x]=r}}}
  return z.felt=(t,b)=>{const x=Math.min(nx-1.001,Math.max(0,(t-x0)/sx)),y=Math.min(ny-1.001,Math.max(0,(b-y0)/sy)),i=Math.floor(x),j=Math.floor(y),u=x-i,w=y-j,k=j*nx+i,l=[[R[k],(1-u)*(1-w)],[R[k+1],u*(1-w)],[R[k+nx],(1-u)*w],[R[k+nx+1],u*w]];let s=0,g=0;for(const[r,f]of l)if(r){s+=r*f;g+=f}return g>.01?s/g:0};
}
const sag=(z,k)=>markOf(k)[7]?z.lip:0;
function decalOf(z,k,[a,b],geo,big=1){
  b+=sag(z,k);  const s=markOf(k)[3]*big,hug=markOf(k)[7]===2,touchy=markOf(k)[7]&&feel(z),n=markOf(k)[7]?hug?26:20:14,O=V(0,z.eyeY,z.deep),ray=new THREE.Raycaster(),cast=d=>{ray.set(O.clone().addScaledVector(d,3),d.clone().negate());const h=ray.intersectObjects(z.face,false)[0];if(!h)return null;const m=h.face.normal.clone();if(m.dot(d)<0)m.negate();return[h.point,m]};
  const d=V(Math.sin(a)*Math.cos(b),Math.sin(b),Math.cos(a)*Math.cos(b)),h=cast(d);if(!h)return null;
  if(hug){geo??=new THREE.PlaneGeometry(1,1,n-1,n-1);const P=geo.attributes.position;let far=h[0].distanceTo(O);for(let i=0;i<n*n;i++){const t=a+(i%n/(n-1)-.5)*(z.deep?3.3:2.5)*s,e=Math.max(-1.5,b+(.5-Math.floor(i/n)/(n-1))*1.3*s),u=V(Math.sin(t)*Math.cos(e),Math.sin(e),Math.cos(t)*Math.cos(e));far=touchy(t,e)||far;u.multiplyScalar(far+.006).add(O);P.setXYZ(i,u.x,u.y,u.z)}P.needsUpdate=true;geo.computeVertexNormals();geo.computeBoundingSphere();return geo}
  const m=h[1].lerp(d,.4).normalize(),u=V(0,1,0).cross(m).normalize(),w=m.clone().cross(u);geo??=new THREE.PlaneGeometry(1,1,n-1,n-1);const P=geo.attributes.position;
  for(let i=0;i<n*n;i++){const p=h[0].clone().addScaledVector(u,((i%n)/(n-1)-.5)*s).addScaledVector(w,(.5-Math.floor(i/n)/(n-1))*s),c=p.clone().sub(O).normalize(),r=touchy&&touchy(Math.atan2(c.x,c.z),Math.asin(c.y)),q=touchy?r&&[c.clone().multiplyScalar(r).add(O),c]:cast(c);if(q&&q[0].distanceTo(p)<Math.max(.12,s*.55))p.copy(q[0]).addScaledVector(q[1],.005);P.setXYZ(i,p.x,p.y,p.z)}
  P.needsUpdate=true;geo.computeVertexNormals();geo.computeBoundingSphere();return geo;
}
function skullOf(a,g){
  const ray=new THREE.Raycaster(),skin=[],mane=[],m=EARS_AT;g.traverse(o=>{if(o.isMesh&&!o.material.transparent&&(o.name==='Head'||o.parent.name==='Head'||a==='dog'&&/Ear/.test(o.name+o.parent.name))){const x=new THREE.Mesh(o.geometry,new THREE.MeshBasicMaterial({side:THREE.DoubleSide}));x.updateMatrixWorld();skin.push(x)}});
  if(a==='lion')g.traverse(o=>{if(o.isMesh&&/Mane/.test(o.name)){const x=new THREE.Mesh(o.geometry,new THREE.MeshBasicMaterial({side:THREE.DoubleSide}));x.updateMatrixWorld();mane.push(x)}});
  const deep=a==='hedgehog'?.16:0,reach=t=>{const d=V(Math.cos(t),Math.sin(t),0);ray.set(d.clone().multiplyScalar(3).add(V(0,m.y,deep)),d.negate());const h=ray.intersectObjects(skin,false)[0];return h?Math.max(.3,3-h.distance):.6},sx=reach(0)/m.x,sy=reach(PI/2)/(m.top-m.y);
  let k=1;for(let t=0;t<=PI/2;t+=.1){const x=Math.cos(t)*m.x*sx,y=Math.sin(t)*(m.top-m.y)*sy,e=Math.atan2(y,x);k=Math.max(k,reach(e)/Math.hypot(x,y))}
  const rim=[...Array(33)].map((_,i)=>{const t=-.4+i*(PI+.8)/32,d=V(Math.cos(t),Math.sin(t),0);ray.set(d.clone().multiplyScalar(3).add(V(0,m.y,deep+.1)),d.negate());const h=ray.intersectObjects(skin,false)[0];return h?Math.min(1,Math.max(.4,3-h.distance)):.58}).map((_,i,l)=>{let n=0,s=0;for(let j=-2;j<=2;j++){const v=l[i+j];if(v){n++;s+=v}}return s/n});
  let front=-1;const q=V();g.traverse(o=>{if(!o.isMesh||!/Ear|Antler/.test(o.name+o.parent.name))return;const P=o.geometry.attributes.position;for(let i=0;i<P.count;i++){q.fromBufferAttribute(P,i);const y=q.y-m.y,r=Math.hypot(q.x,y),t=Math.atan2(y,Math.abs(q.x));if(t>.45&&r<rim[Math.round((t+.4)*32/(PI+.8))]+.2)front=Math.max(front,q.z)}});
  front=Math.min(.36,Math.max(deep*.6,front+.045));
  const along=(from,to)=>{const lean=rim.map((_,i)=>{const t=-.4+i*(PI+.8)/32,v=Math.min(1,Math.max(0,(Math.min(t,PI-t)-from)/(to-from)));return deep*.6+(front-deep*.6)*v*v*(3-2*v)}),arc=lean.map((z,i)=>{const t=-.4+i*(PI+.8)/32,d=V(Math.cos(t),Math.sin(t),0);ray.set(d.clone().multiplyScalar(3).add(V(0,m.y,z)),d.negate());const h=ray.intersectObjects([...skin,...mane],false)[0];return h?Math.min(1,Math.max(.3,3-h.distance)):rim[i]}).map((_,i,l)=>{let n=0,s=0;for(let j=-2;j<=2;j++){const v=l[i+j];if(v){n++;s+=v}}return Math.max(s/n,l[i]-.012)});return[lean,arc]};
  const[lean,arc]=along(-.35,.75),[tilt,loop]=along(.1,.75);
  const eyes=g.getObjectByName('Eyes');eyes.geometry.computeBoundingBox();const e=eyes.geometry.boundingBox;
  const face=[];g.traverse(o=>{if(o.isMesh&&!o.material.transparent&&!/^(Body|Tail|Belly|Back|Ear|Mane|Antler|Spine|Whisker|Curl)/.test(o.name+'')&&!/^(Ear|Mane|Antler|Body)/.test(o.parent.name)){const x=new THREE.Mesh(o.geometry,new THREE.MeshBasicMaterial({side:THREE.DoubleSide}));x.updateMatrixWorld();face.push(x)}});
  const solid=[...skin,...mane];g.traverse(o=>{if(o.isMesh&&/Ear|Antler/.test(o.name+o.parent.name)&&!o.material.transparent){const x=new THREE.Mesh(o.geometry,new THREE.MeshBasicMaterial({side:THREE.DoubleSide}));x.updateMatrixWorld();solid.push(x)}});
  const lugs=[];g.traverse(o=>{if(o.isMesh&&/^Ear/.test(o.name.startsWith('Ear')?o.name:o.parent.name))lugs.push(o)});let ball=m.top-(e.min.y+e.max.y)/2;for(const o of skin){const P=o.geometry.attributes.position;for(let i=0;i<P.count;i++)if(!lugs.some(l=>l.geometry===o.geometry))ball=Math.max(ball,Math.hypot(P.getX(i),P.getY(i)-(e.min.y+e.max.y)/2))}
  const mouth=new THREE.Box3().setFromObject(g.getObjectByName('Mouth')),lip=Math.atan2((mouth.min.y+mouth.max.y)/2-(e.min.y+e.max.y)/2,mouth.max.z-deep)+.24;
  return{kept:{},lip,lugs,ball,skin,solid,face,eyeY:(e.min.y+e.max.y)/2,deep,rim,arc,lean,tilt,loop,front,fit:[sx*k,sy*k],skullY:m.y+(m.top-m.y)*sy*k};
}
function sizeOf(a){
  const g=store['characters/'+a];if(!g)return{top:1.5,wide:.58,head:1.35,skullY:1.4,deep:0,fit:[1,1]};
  return sizes[a]??=(()=>{g.updateMatrixWorld(true);const b=new THREE.Box3();g.traverse(o=>{if(o.isMesh){o.geometry.computeBoundingBox();b.union(o.geometry.boundingBox)}});return{top:b.max.y,wide:b.max.x,head:g.getObjectByName('attach_head').getWorldPosition(V()).y,...skullOf(a,g)}})();
}
const BULB_COLORS=['#ff5f5f','#ffd04a','#6fd486','#6bb4ff'],winds={};
let halo=null;
function windOf(k){
  if(winds[k])return winds[k];
  const a=LIGHTS[k],p=[];for(let i=0;i<a.length;i+=3)p.push(new THREE.Vector3(a[i]/1000,a[i+1]/1000,a[i+2]/1000));
  const c=new THREE.CatmullRomCurve3(p),n=Math.round(c.getLength()/.15),at=[],dots=[[],[],[],[]],mid=k==='body'?0:.92,q=new THREE.Quaternion(),one=new THREE.Vector3(1,1,1),up=new THREE.Vector3(0,-1,0);
  for(let i=0;i<n;i++){const x=c.getPointAt((i+.4)/n),o=new THREE.Vector3(x.x,k==='body'?0:(x.y-mid)*.8,x.z).normalize(),d=o.clone().multiplyScalar(.75).add(new THREE.Vector3(0,-.66,0)).normalize();x.addScaledVector(o,.006);at.push(new THREE.Matrix4().compose(x,q.setFromUnitVectors(up,d),one));x.addScaledVector(d,.03);dots[i%4].push(x.x,x.y,x.z)}
  const lathe=l=>new THREE.LatheGeometry(l.map(([r,y])=>new THREE.Vector2(r,y)),14);
  return winds[k]={at,rope:new THREE.TubeGeometry(c,Math.round(n*7),.0085,7),cap:lathe([[0,-.016],[.0145,-.016],[.0145,.004],[.01,.009],[0,.009]]),bulb:lathe([[0,-.064],[.006,-.061],[.014,-.05],[.021,-.036],[.022,-.026],[.017,-.016],[.011,-.012],[0,-.012]]),dots:dots.map(x=>new THREE.BufferGeometry().setAttribute('position',new THREE.Float32BufferAttribute(x,3)))};
}
let ballGeo=null,starry=null;
function starTex(){
  if(starry)return starry;const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');g.fillStyle='#fff';g.beginPath();g.moveTo(32,2);g.quadraticCurveTo(34,30,62,32);g.quadraticCurveTo(34,34,32,62);g.quadraticCurveTo(30,34,2,32);g.quadraticCurveTo(30,30,32,2);g.fill();return starry=new THREE.CanvasTexture(c);
}
function haloTex(){
  if(halo)return halo;const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d'),r=g.createRadialGradient(32,32,0,32,32,32);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.35,'rgba(255,255,255,.45)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,64,64);return halo=new THREE.CanvasTexture(c);
}
const irisR=d=>d.irisR===undefined?d.iris:d.irisR,IRIS_ON=['dot','button','flat','wide','angry','wink'];
function stain(m){
  const u=m.userData.iris={k:{value:new THREE.Vector2()},c:{value:[new THREE.Color(),new THREE.Color()]}};
  m.onBeforeCompile=s=>{s.uniforms.uIris=u.c;s.uniforms.uIrisOn=u.k;s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform vec3 uIris[2];uniform vec2 uIrisOn;').replace('#include <map_fragment>','#include <map_fragment>\nfloat eyeSide=step(.5,vMapUv.x);\ndiffuseColor.rgb=mix(diffuseColor.rgb,mix(uIris[0],uIris[1],eyeSide),mix(uIrisOn.x,uIrisOn.y,eyeSide));')};
}
const veins={},VEIN=[[[-.065,.082],[-.047,.034],[-.092,-.012]],[[-.006,.1],[.02,.051],[.076,.038]],[[.092,-.003],[.056,-.029],[.075,-.078]],[[-.065,-.056],[-.009,-.054],[.027,-.098]]];
function veinOf(a){
  return veins[a]??=(()=>{
    const g=store['characters/'+a],ray=new THREE.Raycaster(),at=V(0,0,0),eye=new THREE.Box3(),skull=new THREE.Box3(),skin=[],tubes=new THREE.Group(),m=new THREE.MeshStandardMaterial({color:'#c94442',roughness:.9});
    g.updateMatrixWorld(true);g.traverse(o=>{if(!o.isMesh)return;if(o.name==='Eyes'){o.geometry.computeBoundingBox();eye.copy(o.geometry.boundingBox)}if(o.name==='Head'||o.parent.name==='Head'){o.geometry.computeBoundingBox();skull.union(o.geometry.boundingBox)}if(!o.material.transparent&&!/^(Body|Tail|Belly|Back)/.test(o.name)){const x=new THREE.Mesh(o.geometry,new THREE.MeshBasicMaterial({side:THREE.DoubleSide}));x.updateMatrixWorld();skin.push(x)}});
    const cx=Math.min(.34,skull.max.x*.58),cy=Math.min((eye.min.y+eye.max.y)/2+.26,skull.max.y-.2),stick=(x,y)=>{ray.set(V(x,y,3),V(0,0,-1));const h=ray.intersectObjects(skin,false)[0];return h?h.point.z:null};
    for(const row of VEIN){
      let z=stick(cx,cy)??.3;const pts=row.map(([x,y])=>{z=stick(cx+x,cy+y)??z;return V(cx+x,cy+y,z-.001)}),line=new THREE.CatmullRomCurve3(pts);
      const add=(geo,p)=>{const x=new THREE.Mesh(geo,m);if(p)x.position.copy(p);tubes.add(x)};
      add(new THREE.TubeGeometry(line,20,.0165,12));for(const p of[pts[0],pts.at(-1)])add(new THREE.SphereGeometry(.0165,14,12),p);
    }
    const hold=new THREE.Group();hold.name='Vein';hold.applyMatrix4(g.getObjectByName('head').matrixWorld.clone().invert());hold.add(tubes);return hold;
  })();
}
function patternTex(base,kind){
  const cv=document.createElement('canvas');cv.width=cv.height=128;const g=cv.getContext('2d');
  const b=new THREE.Color(base),l=b.getHSL({}).l,ink=b.clone().lerp(new THREE.Color(l>.55?'#4f4352':'#ffffff'),l>.55?.3:.6).getStyle();
  g.fillStyle=b.getStyle();g.fillRect(0,0,128,128);g.fillStyle=ink;
  if(kind==='stripe')for(let y=0;y<128;y+=32)g.fillRect(0,y+10,128,12);
  else if(kind==='check'){g.globalAlpha=.5;g.fillRect(0,0,64,128);g.fillRect(0,0,128,64);g.globalAlpha=1}
  else if(kind==='plaid'){g.globalAlpha=.32;g.fillRect(14,0,36,128);g.fillRect(0,14,128,36);g.globalAlpha=.75;for(const v of[28,92]){g.fillRect(v,0,5,128);g.fillRect(0,v,128,5)}g.globalAlpha=1}
  else if(kind==='tartan'){g.globalAlpha=.42;g.fillRect(8,0,48,128);g.fillRect(0,8,128,48);g.globalAlpha=.85;g.fillStyle=l>.55?b.clone().lerp(new THREE.Color('#d9515c'),.6).getStyle():'#f3dfa6';for(const v of[88,102]){g.fillRect(v,0,3,128);g.fillRect(0,v,128,3)}g.globalAlpha=1}
  else if(kind==='glen'){g.globalAlpha=.5;for(let i=0;i<128;i+=8){g.fillRect(i,0,3,64);g.fillRect(0,i,64,3);if(i>=64){g.fillRect(i,64,3,64);g.fillRect(64,i,64,3)}}g.globalAlpha=.7;g.fillRect(62,0,4,128);g.fillRect(0,62,128,4);g.globalAlpha=1}
  else if(kind==='lace'){g.globalAlpha=.55;g.strokeStyle=ink;g.lineWidth=2;for(const[x,y]of[[0,0],[64,64],[128,0],[0,128],[128,128]]){for(let i=0;i<8;i++){const a=i*PI/4;g.beginPath();g.ellipse(x+Math.cos(a)*18,y+Math.sin(a)*18,12,6,a,0,7);g.stroke()}g.beginPath();g.arc(x,y,5,0,7);g.fill()}for(const[x,y]of[[64,0],[0,64],[64,128],[128,64]]){g.beginPath();g.arc(x,y,9,0,7);g.stroke();g.beginPath();g.arc(x,y,3,0,7);g.fill()}g.globalAlpha=1}
  else if(kind==='damask'){g.globalAlpha=.5;for(const[x,y]of[[32,32],[96,96]]){for(const[a,w,h]of[[0,8,24],[.9,6,17],[-.9,6,17]])for(const f of[1,-1]){g.beginPath();g.ellipse(x+Math.sin(a)*13*f,y-Math.cos(a)*13*f,w*.6,h*.6,a,0,7);g.fill()}}for(const[x,y]of[[96,32],[32,96]]){g.beginPath();g.moveTo(x,y-10);g.lineTo(x+6,y);g.lineTo(x,y+10);g.lineTo(x-6,y);g.fill()}g.globalAlpha=1}
  else if(kind==='flower')for(const[x,y,z]of[[30,34,1],[94,98,1],[96,30,.6],[30,98,.6]]){g.fillStyle=ink;for(let i=0;i<5;i++){const a=i*PI*.4-PI/2;g.beginPath();g.arc(x+Math.cos(a)*9*z,y+Math.sin(a)*9*z,7*z,0,7);g.fill()}g.fillStyle='#ffe9a8';g.beginPath();g.arc(x,y,5*z,0,7);g.fill()}
  else if(kind==='knit'||kind==='rib'){g.strokeStyle=ink;g.lineCap='round';g.lineWidth=5;g.globalAlpha=kind==='rib'?.3:.34;for(let x=0;x<128;x+=32)if(kind==='rib')g.fillRect(x+4,0,9,128);else for(let y=-16;y<144;y+=21.334){g.beginPath();g.moveTo(x+4,y);g.lineTo(x+16,y+13);g.lineTo(x+28,y);g.stroke()}g.globalAlpha=1}
  else if(kind==='camo'){for(const[c,n,l]of[['#000',.22,[[20,24,26,14],[92,18,24,13],[58,70,28,15],[14,98,22,13],[108,100,26,15]]],['#fff',.24,[[56,30,20,11],[110,56,20,12],[26,62,22,10],[76,108,24,11]]],['#000',.42,[[40,48,14,8],[84,44,16,8],[96,82,13,8],[44,112,15,8],[8,8,12,7]]]]){g.fillStyle=c;g.globalAlpha=n;for(const[x,y,w,h]of l)for(const a of[-128,0,128])for(const b of[-128,0,128]){g.beginPath();for(let i=0;i<=24;i++){const t=i*PI/12,r=1+.22*Math.sin(3*t+x)+.13*Math.sin(5*t+y);g.lineTo(x+a+Math.cos(t)*w*r,y+b+Math.sin(t)*h*r)}g.fill()}}g.globalAlpha=1}
  else if(kind==='argyle'){g.globalAlpha=.5;for(const[x,y]of[[32,32],[96,96]]){g.beginPath();g.moveTo(x,y-32);g.lineTo(x+32,y);g.lineTo(x,y+32);g.lineTo(x-32,y);g.fill()}g.globalAlpha=.9;g.strokeStyle=ink;g.lineWidth=2.5;g.setLineDash([6,4]);for(const o of[-128,-64,0,64,128]){g.beginPath();g.moveTo(o,0);g.lineTo(o+128,128);g.moveTo(o+128,0);g.lineTo(o,128);g.stroke()}g.setLineDash([]);g.globalAlpha=1}
  else if(kind==='dot')for(const[x,y]of[[32,32],[96,96]]){g.beginPath();g.arc(x,y,12,0,7);g.fill()}
  else if(kind==='star')for(const[x,y]of[[32,34],[96,98]]){g.beginPath();for(let i=0;i<10;i++){const a=i*PI/5-PI/2,r=i%2?6.5:15;g.lineTo(x+Math.cos(a)*r,y+Math.sin(a)*r)}g.fill()}
  const t=new THREE.CanvasTexture(cv);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=4;return t;
}
function printOn(m,color,kind){
  if(kind==='plain'){m.color.set(color);return}
  m.color.set('#fff');m.userData.print=patternTex(color,kind);
}
function drape(top){
  if(top.userData.draped)return;top.userData.draped=true;const L=top.isMesh?[top]:top.children;let low=9,leg=0,all=0;
  for(const o of L){const{position:p,skinIndex:J,skinWeight:W}=o.geometry.attributes,on=o.skeleton.bones.map(b=>/^(thigh|shin|foot)/.test(b.name));for(let i=0;i<p.count;i++){low=Math.min(low,p.getY(i));all++;for(let q=0;q<4;q++)if(on[J.getComponent(i,q)])leg+=W.getComponent(i,q)}}
  if(low>.155||leg/all>.2)return;top.userData.lap=true;
  for(const o of L){
    const{position:p,skinIndex:J,skinWeight:W}=o.geometry.attributes,n=o.skeleton.bones.length,j=new Uint16Array(p.count*4),w=new Float32Array(p.count*4);
    for(let i=0;i<p.count;i++){
      const x=p.getX(i),z=p.getZ(i),t=(1-smooth(.12,.215,p.getY(i)))*smooth(.02,.16,Math.abs(z)),r=smooth(-.13,.13,x),back=z<0?1:0,m=[0,1,2,3].map(q=>[J.getComponent(i,q),W.getComponent(i,q)]).sort((a,b)=>b[1]-a[1]);
      if(t>0){const k=(1-t)/(m[0][1]+m[1][1]||1);m[0][1]*=k;m[1][1]*=k;m[2]=[n+back,t*(1-r)];m[3]=[n+2+back,t*r]}
      m.forEach((e,q)=>{j[i*4+q]=e[0];w[i*4+q]=e[1]});
    }
    o.geometry.setAttribute('skinIndex',new THREE.Uint16BufferAttribute(j,4));o.geometry.setAttribute('skinWeight',new THREE.Float32BufferAttribute(w,4));
  }
}
function shade(m,under){
  const t=m.userData.print;if(!t&&!under)return;
  m.onBeforeCompile=s=>{
    if(t)s.uniforms.uPrint={value:t};
    s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vRest,vRestN;').replace('#include <begin_vertex>','#include <begin_vertex>\nvRest=position;vRestN=normal;');
    s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vRest,vRestN;uniform sampler2D uPrint;')
      .replace('#include <map_fragment>',(under==='corset'?'if(abs(vRest.x)<.3&&vRest.y>.185&&vRest.y<.3)discard;':under?`if(abs(vRest.x)>.34||abs(vRest.x)>.13&&vRest.y>${under})discard;`:'')+(t?'vec3 pw=pow(abs(normalize(vRestN)),vec3(6.));pw.y*=.2;pw/=pw.x+pw.y+pw.z;vec3 pp=vRest/.2;diffuseColor.rgb*=texture2D(uPrint,pp.zy).rgb*pw.x+texture2D(uPrint,pp.xz).rgb*pw.y+texture2D(uPrint,pp.xy).rgb*pw.z;':''));
  };
  m.customProgramCacheKey=()=>'cloth'+!!t+(under||'');
}
const ratio=(to,from,part)=>{const a=new THREE.Color(to),b=new THREE.Color(from);return new THREE.Color(Math.min(1,a.r*part.r/b.r),Math.min(1,a.g*part.g/b.g),Math.min(1,a.b*part.b/b.b))};
const MAIN={hamster:'MAT_Pattern',redpanda:'MAT_Head'},FOLLOW=['MAT_Body','MAT_Head','MAT_Pattern','MAT_Pattern_Ear','MAT_Stripe','MAT_Mane','MAT_Patch','MAT_Curl'],EAR_FOLLOW=['cat','bear','otter','hamster'];
const EYES_ON_FUR=a=>!['penguin','redpanda','hamster'].includes(a),MOUTH_ON_FUR=['cat','mouse','rabbit','dog','hedgehog'];
const bareOf=d=>!!d.coat&&d.animal==='hamster';
function dye(m){
  const u=m.userData.coat={c:{value:new THREE.Color()},k:{value:0}};
  m.onBeforeCompile=s=>{
    s.uniforms.uCoat=u.c;s.uniforms.uCoatOn=u.k;
    s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vRest;').replace('#include <begin_vertex>','#include <begin_vertex>\nvRest=position;');
    s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vRest;uniform vec3 uCoat;uniform float uCoatOn;\nfloat bar(vec2 p,float x,float a,float b,float w){return length(vec2(p.x-x-(p.y-a)*x*.12,p.y-clamp(p.y,a,b)))-w;}').replace('#include <map_fragment>',`#include <map_fragment>
{vec3 p=vRest;float head=step(.55,p.y),e=max(fwidth(p.x)+fwidth(p.y)+fwidth(p.z),.004)*.7;
vec2 q=vec2(p.x,atan(p.y-.86,p.z)*.42);float d=min(bar(q,0.,.3,.56,.037),min(bar(q,-.145,.345,.5,.033),bar(q,.145,.345,.5,.033)));
float a=(1.-smoothstep(-e,e,d))*head*(1.-smoothstep(.53,.54,length(p.yz-vec2(.86,0.))))*uCoatOn;
diffuseColor.rgb=mix(diffuseColor.rgb,uCoat,a);}`);
  };
  m.customProgramCacheKey=()=>'coat';
}
function paintFur(mats,d){
  const own=ANIMALS.find(a=>a[0]===d.animal)[2],fur=d.fur||own,dark=lum(fur)<.1,bare=bareOf(d),main=bare?'MAT_Body':MAIN[d.animal]||'MAT_Body';
  for(const[k,m]of Object.entries(mats)){
    const base=m.userData.base??=m.color.clone();m.color.copy(base);{const u=m.userData.coat;if(u){u.c.value.set(d.coatC||'#8f8681');u.k.value=d.coat?1:0}}
    if(bare&&k==='MAT_Pattern_Ear'){m.color.copy(d.fur?new THREE.Color(fur):mats.MAT_Body.userData.base||mats.MAT_Body.color);continue}
    if(k===main){if(d.fur)m.color.set(fur)}
    else if(d.fur&&FOLLOW.includes(k)&&!(d.animal==='hamster'&&k==='MAT_Body')){m.color.copy(ratio(fur,own,base));if(dark)m.color.lerp(new THREE.Color('#fff'),.16)}
    else if(k==='MAT_EarInner'){if(d.ear)m.color.set(d.ear);else if(d.fur&&EAR_FOLLOW.includes(d.animal))m.color.copy(ratio(fur,own,base))}
  }
  mats.MAT_Fume.color.set(d.animal==='hamster'||lum(fur)>.62?'#ee9591':dark?'#f08a86':'#d9514e');
  if(d.fur&&dark){
    const pale='#fff1e4';if(EYES_ON_FUR(d.animal))mats.MAT_Eyes.color.set(pale);
    if(MOUTH_ON_FUR.includes(d.animal))for(const k of['MAT_Mouth','MAT_Nose','MAT_Whisker'])mats[k]?.color.set(pale);
  }
}
const loose=o=>o.traverse(x=>{x.skeleton?.dispose();if(x.isInstancedMesh)x.dispose()});
function ownMats(o,mats={}){
  o.traverse(x=>{if(!x.isMesh)return;x.frustumCulled=false;x.castShadow=!x.material.transparent;x.receiveShadow=!x.material.transparent;x.material=mats[x.material.name]??=x.material.clone()});
  return mats;
}
let veils=0;
function makeDoll(){
  const veil=++veils%255+1;
  const root=new THREE.Group(),rig=new THREE.Group(),hit=new THREE.Mesh(new THREE.BoxGeometry(1,1,1));hit.visible=false;root.add(rig,hit);
  const at={x:0,y:0,z:0,rx:0,ry:0,rz:0,gp:0,gy:0},to={...at};let body=null,tears=null,vein=null,fume=null,mats={},legs={},bones={},cur={},goal={},own={},extras=[],trash=[],bulbs=[],face='open',shown='',data=null,last=null,flap=0,swing=0,held=null,hold=null,skirted=false,tip=null,gloom=null,glow=null,paint={},pins={},sq=0,spot={x:0,y:0,z:0},tune=null;
  const Q=()=>new THREE.Quaternion(),q1=Q(),q2=Q();
  const setFace=()=>{
    if(!body)return;const f=FACES.find(x=>x[0]===face),eye=f[2]||data.eye||EYE_OWN[data.animal]||'flat';
    tears.visible=face==='cry';vein.visible=face==='angry';fume.visible=vein.visible&&data.animal!=='penguin';mats.MAT_Eyes.map=store['eyes_'+eye];{const u=mats.MAT_Eyes.userData.iris;if(u)[data.iris,irisR(data)].forEach((v,n)=>{u.k.value.setComponent(n,v&&IRIS_ON.includes(eye)?1:0);u.c.value[n].set(v||'#000')})}if(data.animal!=='penguin')mats.MAT_Mouth.map=f[3]?store['mouth_'+f[3]]:own.mouth;
  };
  const put=()=>{
    root.position.set(at.x,at.y,at.z);root.rotation.set(at.rx,at.ry,at.rz);if(!body)return;
    for(const k of BENT)bones[k].quaternion.copy(cur[k]);for(const k in legs){const{own:o,cur:c}=legs[k];bones[k].position.set(o.x+c[0],o.y+c[1],o.z+c[2]);bones[k].scale.set(c[4],c[3],c[4]);lay(k)}
    if(swing&&!hold)for(const k of['upper_armL','upper_armR'])if(goal[k].bent)bones[k].quaternion.multiply(q1.setFromAxisAngle(new THREE.Vector3(0,0,1),swing*(k==='upper_armL'?1:-1)));
    if(at.gp||at.gy){root.updateMatrixWorld(true);const h=bones.head,p=root.getWorldQuaternion(Q()).invert().multiply(h.parent.getWorldQuaternion(Q()));h.quaternion.copy(p.clone().invert().multiply(Q().setFromEuler(new THREE.Euler(at.gp,at.gy,0,'YXZ'))).multiply(p).multiply(h.quaternion))}
    if(held){root.updateMatrixWorld(true);held.parent.getWorldQuaternion(q1).invert();held.quaternion.copy(q1.multiply(root.getWorldQuaternion(q2)));if(held.name==='vstick'){held.position.copy(held.userData.seat);if(tip){held.quaternion.multiply(q1.setFromEuler(tip));held.position.add(new THREE.Vector3(.17*held.scale.x,.23,.13).multiplyScalar(-tip.in).applyQuaternion(held.quaternion))}}}
  };
  function lay(k){
    const{own:o,cur:c,laps}=legs[k],q=cur[k].clone().multiply(own[k].clone().invert()),a=2*Math.atan2(q.x,q.w);
    laps.forEach((b,i)=>{const t=i?Math.max(0,a):Math.max(0,-a),n=Math.min(1,t/.7);b.quaternion.setFromAxisAngle(new THREE.Vector3(1,0,0),(i?1:-1)*t*.31).multiply(own[k]);b.position.set(o.x+c[0]*n,o.y+c[1]*n+.06*n,o.z+c[2]*n*.62)});
  }
  function bend(v,hand,side){
    for(const k of BENT){bones[k].quaternion.copy(own[k]);goal[k].bent=false}
    rig.updateMatrixWorld(true);const inv=rig.getWorldQuaternion(Q()).invert(),L=(v.b||[]).filter(b=>!hold||!b[0].startsWith('upper_arm'));if(hold){L.push(...arm('L',1.4,.02),...arm('R',1.4,.02));hold.position.y=hold.userData.lift+(v.m&&v.low?.05:0);hold.position.z=hold.userData.near+(v.m&&v.low?.1:0)}if(v.h)L.push(['head',[0,0,1],v.h*side*(hand==='L'?-1:1)]);if(v.p)L.push(['head',[1,0,0],v.p]);
    for(let[k,ax,a]of L){
      if(hand==='L'){k=k.replace(/[LR]$/,c=>c==='L'?'R':'L');ax=[ax[0],-ax[1],-ax[2]]}
      const b=bones[k],p=inv.clone().multiply(b.parent.getWorldQuaternion(Q())),w=p.clone().multiply(b.quaternion);
      b.quaternion.copy(p.invert().multiply(Q().setFromAxisAngle(new THREE.Vector3(...ax),a)).multiply(w));b.updateMatrixWorld(true);goal[k].bent=true;
    }
    for(const k of BENT)goal[k].copy(bones[k].quaternion);
    for(const k in legs){const l=hand==='L',g=v.m?.[l?k.replace(/[LR]$/,c=>c==='L'?'R':'L'):k]||[0,0,0,1,1];legs[k].goal=[l?-g[0]:g[0],...g.slice(1)];if(skirted&&v.m&&v.low){legs[k].goal[1]-=.04;legs[k].goal[4]=.62}}
  }
  function wear(name,color,pattern,under){
    const src=store['clothes/'+name],knit=KNITTED.includes(name);
    let top;src.traverse(o=>{if(o.userData.hides)top=o});
    const g=new THREE.Group(),mine={},same=new Map();
    drape(top);skirted=skirted||!!top.userData.lap;
    for(const o of top.isMesh?[top]:top.children){const c=o.clone();let s=same.get(o.skeleton);if(!s){const B=o.skeleton.bones,I=o.skeleton.boneInverses,L=['thighL','thighR'].flatMap(k=>[0,1].map(i=>[legs[k].laps[i],I[B.findIndex(b=>b.name===k)]]));same.set(o.skeleton,s=new THREE.Skeleton([...B.map(b=>body.getObjectByName(b.name)),...L.map(l=>l[0])],[...I,...L.map(l=>l[1])]))}c.bind(s,o.bindMatrix);g.add(c)}
    ownMats(g,mine);if(SHIFT.includes(name)&&mine.MAT_Line1){const q=new THREE.Color(color),w=mine.MAT_Cloth.color;if(Math.hypot(q.r-w.r,q.g-w.g,q.b-w.b)>.05)mine.MAT_Line1.color.copy(q).lerp(new THREE.Color(lum(color)>.22?'#2e2733':'#ffffff'),.5)}tint(mine.MAT_Cloth,mine.MAT_ClothTrim,color);printOn(mine.MAT_Cloth,color,knit&&pattern==='plain'?'knit':pattern);if(knit&&mine.MAT_ClothTrim)printOn(mine.MAT_ClothTrim,'#'+mine.MAT_ClothTrim.color.getHexString(),'rib');for(const m of Object.values(mine))shade(m,under);
    body.add(g);extras.push(g);trash.push(...Object.values(mine));
    for(const h of top.userData.hides){const o=body.getObjectByName(h);if(o)o.visible=false}
  }
  function tint(m,trim,color){if(trim&&lum('#'+trim.color.getHexString())<.8&&lum('#'+m.color.getHexString())>.02)trim.color.copy(ratio(color,'#'+m.color.getHexString(),trim.color));m.color.set(color)}
  function cord(color){
    const wire=new THREE.MeshStandardMaterial({color:color||'#4c7a52',roughness:.7}),cap=new THREE.MeshStandardMaterial({color:'#8a8f7a',roughness:.6});trash.push(wire,cap);
    const lamp=BULB_COLORS.map((c,i)=>{const m=new THREE.MeshStandardMaterial({color:c,emissive:c,roughness:.35}),h=new THREE.PointsMaterial({color:c,map:haloTex(),size:.2,transparent:true,depthWrite:false,opacity:.5});trash.push(m,h);bulbs.push([m,h,i]);return[m,h]});
    const wind=k=>{
      const w=windOf(k),g=new THREE.Group(),add=(geo,m,n)=>{const q=new THREE.InstancedMesh(geo,m,n.length);n.forEach((x,i)=>q.setMatrixAt(i,x));q.castShadow=true;q.frustumCulled=false;g.add(q)};
      const rope=new THREE.Mesh(w.rope,wire);rope.castShadow=true;g.add(rope);add(w.cap,cap,w.at);lamp.forEach(([m,h],i)=>{add(w.bulb,m,w.at.filter((_,j)=>j%4===i));const q=new THREE.Points(w.dots[i],h);q.frustumCulled=false;q.renderOrder=3;g.add(q)});return g;
    };
    const head=wind(data.animal);if(hoodOf(data)){head.scale.setScalar(1.085);head.position.y=-.92*.085}
    for(const[bone,o]of[['head',head],['spine',wind('body')]]){const h=new THREE.Group();h.applyMatrix4(store['characters/'+data.animal].getObjectByName(bone).matrixWorld.clone().invert());h.add(o);body.getObjectByName(bone).add(h);extras.push(h)}
  }
  const rest=()=>store['characters/'+data.animal].getObjectByName('head').matrixWorld;
  const dim=v=>{if(gloom)gloom.uniforms.k.value=v<0?1+v*.65:1+v*.6};
  function shadeOn(){
    const z=sizeOf(data.animal),h=new THREE.Group(),t=new THREE.Color(data.markC?.shade||markOf('shade')[2]).getRGB({},THREE.SRGBColorSpace);h.applyMatrix4(rest().clone().invert());gloom=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.MultiplyBlending,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-2,stencilWrite:true,stencilRef:veil,stencilFunc:THREE.NotEqualStencilFunc,stencilZPass:THREE.ReplaceStencilOp,uniforms:{r:{value:z.ball},c:{value:V(t.r,t.g,t.b)},k:{value:1},o:{value:V(0,z.eyeY,z.deep)}},
      vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
      fragmentShader:'varying vec3 p;uniform vec3 c,o;uniform float k,r;void main(){vec3 q=p-o;float a=abs(atan(q.x,q.z)),b=atan(q.y,length(q.xz)),e=mix(-.1,-.17,smoothstep(0.,.4,a))+.13*smoothstep(.45,.95,a)+min(.6,.3*pow(max(0.,a-.95),2.)),w=fwidth(b-e)+.004,s=smoothstep(-w,w,b-e)*smoothstep(-.24,.08,q.z)*(1.-smoothstep(r*1.01,r*1.4,length(q)))*mix(.55,1.,smoothstep(-.1,.5,b))*k;gl_FragColor=vec4(mix(vec3(1.),c,min(s,1.)),1.);}'});trash.push(gloom);dim(data.markS?.shade||0);
    let bald=false;body.traverse(o=>{if(!o.isBone&&/^Ear/.test(o.name)&&!o.visible)bald=true});for(const f of bald?z.face:[...z.face,...z.lugs]){const o=new THREE.Mesh(f.geometry,gloom);o.frustumCulled=false;o.renderOrder=-2;h.add(o)}body.getObjectByName('head').add(h);extras.push(h);
  }
  function lower(){
    const low=!data.marks?.fullbeard&&['curlstache','gullstache'].some(k=>{const p=data.marks?.[k],q=markOf(k)[4];return p&&!barred(data.animal,k)&&Math.hypot(p[0]-q[0],p[1]-q[1])<.1});
    body.getObjectByName('Mouth').traverse(o=>{if(!o.isMesh)return;o.renderOrder=-.75;const g=o.userData.flat??=o.geometry;o.geometry=low?drops[g.uuid]??=(()=>{const c=g.clone(),U=c.attributes.uv=c.attributes.uv.clone();for(let i=0;i<U.count;i++)U.setY(i,U.getY(i)-.15);return c})():g});
  }
  function mark(k){
    if(k==='shade'){shadeOn();return}const m=markOf(k);if(barred(data.animal,k)||m[7]===1&&data.acc.some(x=>['medmask','gasmask','foxmask'].includes(x)))return;const z=sizeOf(data.animal),big=markSize(data,k),p=data.marks[k],tex=new THREE.CanvasTexture(drawMark(k,data.markC?.[k]||m[2]));tex.colorSpace=THREE.SRGBColorSpace;tex.anisotropy=4;
    const mt=new THREE.MeshStandardMaterial({map:tex,transparent:true,depthWrite:false,roughness:.95,polygonOffset:true,polygonOffsetFactor:-1});if(m[7]){mt.polygonOffsetFactor=-4;mt.polygonOffsetUnits=-8;mt.normalMap=puffOf(k);mt.normalScale.set(1,1)}mt.userData.print=tex;trash.push(mt);const h=new THREE.Group();h.applyMatrix4(rest().clone().invert());
    paint[k]=[];for(const s of m[5]?[1,-1]:[1]){const g=decalOf(z,k,[p[0]*s,p[1]],null,big);if(!g)continue;const o=new THREE.Mesh(g,mt);if(s<0)g.attributes.uv.array.forEach((v,i,l)=>{if(!(i%2))l[i]=1-v});o.frustumCulled=false;o.renderOrder=markLow(data,k)?m[7]?-.5:-1:1;h.add(o);paint[k].push([o,s])}
    body.getObjectByName('head').add(h);extras.push(h);
  }
  function touch(ray,k){
    if(!body)return null;const m=bones.head.matrixWorld.clone().multiply(rest().clone().invert()).invert(),r=new THREE.Raycaster(ray.ray.origin.clone().applyMatrix4(m),ray.ray.direction.clone().transformDirection(m)),z=sizeOf(data.animal),h=r.intersectObjects(z.face,false)[0];if(!h)return null;
    const p=h.point.sub(V(0,z.eyeY,z.deep));return[Math.atan2(p.x,p.z),Math.atan2(p.y,Math.hypot(p.x,p.z))-(k?sag(z,k):0)];
  }
  function cover(a,color){
    const o=store['hoods/'+data.animal].clone(),mine={},bone=body.getObjectByName('head'),h=new THREE.Group();ownMats(o,mine);
    mine.MAT_Acc.color.set(color);HOOD_TRIM.includes(a)?mine.MAT_AccTrim.color.set('#fffaf5'):mine.MAT_AccTrim.color.set(color).multiplyScalar(.9);o.traverse(x=>{if(['Teeth','Icing','Koala','Penguin','Bear'].includes(x.name))x.visible=x.name===HOOD_MARK[a]});
    h.applyMatrix4(store['characters/'+data.animal].getObjectByName('head').matrixWorld.clone().invert());h.add(o);bone.add(h);extras.push(h);trash.push(...Object.values(mine));
    body.traverse(x=>{if(/^(Ear|Mane|Antlers|Curl|Whiskers)/.test(x.name)&&!x.isBone||/^Spines(_\d+)?$/.test(x.name))x.visible=false});vein.position.z+=.06;vein.position.y+=.02;
  }
  function snout(a,color){
    if(data.acc.some(x=>['medmask','gasmask','foxmask'].includes(x)))return;
    const z=sizeOf(data.animal),R=.088,src=store['characters/'+data.animal],mouth=new THREE.Box3().setFromObject(src.getObjectByName('Mouth')),y=(mouth.min.y+mouth.max.y)/2+.022+R*.8,ray=new THREE.Raycaster(V(0,y,3),V(0,0,-1)),p=ray.intersectObjects(z.skin,false)[0]?.point;if(!p)return;let up=y;if(data.animal==='penguin'){const b=new THREE.Box3().setFromObject(src.getObjectByName('Beak'));up=(b.min.y+b.max.y)/2+.03;p.z=b.max.z-.05}
    const lit=a==='glownose',h=new THREE.Group(),m=new THREE.MeshPhysicalMaterial({color,roughness:lit?.25:.38,clearcoat:.7,clearcoatRoughness:.25,emissive:color,emissiveIntensity:lit?.6:.05}),o=new THREE.Mesh(ballGeo??=new THREE.SphereGeometry(1,40,28),m);
    o.scale.setScalar(R);o.position.set(0,up,p.z+R*.5);o.castShadow=!lit;h.applyMatrix4(rest().clone().invert());h.add(o);trash.push(m);
    if(lit){const at=(l,c,map,size)=>{const mt=new THREE.SpriteMaterial({color:c,map,transparent:true,depthWrite:false,opacity:.5}),q=new THREE.Sprite(mt);trash.push(mt);q.position.set(...l);q.scale.setScalar(size);q.renderOrder=3;h.add(q);return mt},f=o.position,near=f.z+R;
      glow={m,halo:at([0,up,near],color,haloTex(),.5),stars:[[-.12,.1,.17],[.13,.055,.13],[.1,-.1,.1]].map(([x,w,s],i)=>at([x,up+w,near+.02],'#fff6e6',starTex(),s))}}
    body.getObjectByName('head').add(h);extras.push(h);
  }
  function hang(a,color,hand){
    if(a==='lights'){cord(color);return}if(slotOf(a)==='nose'){snout(a,color||accOf(a)[3]);return}
    const wrap=slotOf(a)==='hood',same=(wrap||slotOf(a)==='tail'&&a!=='unitail')&&!color&&data.top==='onesie'&&!['pandahood','pomtail'].includes(a);
    if(same)color=data.color;if(wrap){cover(a,color||accOf(a)[3]);if(HOOD_BARE.includes(a))return}
    let src;store[accFile(a)].traverse(o=>{if(o.userData.attach)src=o});let o=src.clone();const mine={},slot=[].concat(src.userData.attach),name=slot.length>1?'attach_hand'+hand:slot[0];
    ownMats(o,mine);if(['halfrims','monocle','sportgoggles','snorkel'].includes(a)&&mine.MAT_Glass){const v=mine.MAT_Glass;v.transparent=true;v.opacity=.28;v.roughness=.15;v.depthWrite=false}if(mine.MAT_Veil){const v=mine.MAT_Veil;v.transparent=true;v.opacity=.62;v.side=THREE.DoubleSide;v.depthWrite=false}if(MASKS.includes(a))maskOn(a,o,sizeOf(data.animal),data.animal,data.perch==='up'&&RIMS.includes(a));if(['sportgoggles','snorkel'].includes(a)){const s=new THREE.Mesh(bandOf(sizeOf(data.animal),store['characters/'+data.animal].getObjectByName('attach_face').getWorldPosition(V())),mine.MAT_AccTrim);s.castShadow=s.receiveShadow=true;s.frustumCulled=false;o.add(s);mine.MAT_Glass.opacity=.1;mine.MAT_Glass.color.set('#f2fbff');mine.MAT_Glass.emissive.set('#cfe9f5');mine.MAT_Glass.emissiveIntensity=.5;o.traverse(m=>{if(m.material===mine.MAT_Glass)m.castShadow=m.receiveShadow=false})}const base=o;if(color&&mine.MAT_Acc)tint(mine.MAT_Acc,a==='crown'?null:mine.MAT_AccTrim,color);if(a==='sash'&&!UNDER_OPEN.includes(wornOf(data,'outer')))shade(mine.MAT_Acc,.1);if(slot.length>1&&hand==='L')o.scale.x*=-1;
    const w=/^world:(.+)/.exec(name),bone=body.getObjectByName((w?w[1]:name).replace('.',''));
    if(SIDED.includes(a)&&data.patch==='right'){const flip=new THREE.Group();o.position.x*=-1;flip.scale.x=-1;flip.add(o);o=flip}if(w){const z=sizeOf(data.animal),c=store['characters/'+data.animal].getObjectByName(bone.name),h=new THREE.Group();h.applyMatrix4(c.matrixWorld.clone().invert());if(['headphones','earmuffs'].includes(a)&&!hoodOf(data))phones(a,o,z);if(ARCS.includes(a))mould(a,o,z);else if(slotOf(a)==='pin'){o.position.set(0,0,0);clasp(a,o,z,hoodOf(data)?.06:PUFF[data.acc.find(x=>PUFF[x])]||.01)}else if(['ear','hood'].includes(slotOf(a))||FITTED.includes(a)){const wig=WIGS.includes(a),grow=hoodOf(data)&&slotOf(a)!=='hood'?1.08:wig?z.deep?1.12:1.045:1;o.scale.set(z.fit[0]*grow,z.fit[1]*grow,z.deep&&a==='veil'?.78:1);o.position.set(0,EARS_AT.y*(1-z.fit[1]*grow),z.deep*(a==='veil'||wig?.68:.35))}if(HUGS.includes(a)){const b=new THREE.Box3().setFromObject(o);hold=o;o.userData.lift=Math.max(0,Math.min(.35-(b.min.y+b.max.y)/2,.5-b.max.y));o.userData.near=.255-b.min.z}h.add(o);bone.add(h);extras.push(h)}
    else bone.add(o);
    if(['scarf','muffler'].includes(a)&&[data.top,wornOf(data,'outer')].some(x=>HOODED.includes(x))){o.scale.set(1.06,1,1.12);o.position.z-=.035}
    if(data.perch==='up'&&RIMS.includes(a)){const g=PUFF[data.acc.find(x=>PUFF[x])];if(g){o.position.z+=g*.75;o.position.y+=g*.5}}
    if(a==='backpack'&&wornOf(data,'outer')!=='none')o.scale.set(1.15,1,1.17);
    if(WIGS.includes(a)){body.traverse(x=>{if(/^(Ear|Mane|Antlers|Curl)/.test(x.name)&&!x.isBone||/^Spines(_\d+)?$/.test(x.name))x.visible=false});vein.position.z+=.08}
    if(a==='veil'||WIGS.includes(a))body.traverse(x=>{if(/^Whiskers/.test(x.name)&&data.animal==='mouse')x.visible=false});
    if(a==='pompom'){const b=o.clone();body.getObjectByName('attach_hand'+(hand==='L'?'R':'L')).add(b);extras.push(b)}
    if(hoodOf(data)&&slotOf(a)==='face')o.scale.multiplyScalar(.965);
    extras.push(o);trash.push(...Object.values(mine));if(['balloon',...BAGS,...STICKS].includes(a)){held=o;o.name=a}if(!w&&hoodOf(data)&&slotOf(a)==='head')o.position.y+=.045;if(STICKS.includes(a)&&a!=='snake')o.position.x+=Math.min(.12,Math.max(0,sizeOf(data.animal).wide-.6))*(hand==='L'?-1:1);if(a==='vstick')o.userData.seat=o.position.clone();if(a==='sailorknot'&&collared(data))o.position.z+=data.outer==='cardigan'?.012:.035;
    if(MOVES.includes(a))pin(a,base,o,bone);
  }
  function pin(a,base,o,bone){
    const z=sizeOf(data.animal),raw=[];base.traverse(m=>{if(m.isMesh)raw.push([m,m.geometry])});let made=[];const drop=()=>{made.forEach(g=>g.dispose());made=[]};trash.push({userData:{},dispose:drop});
    let seat=null,from=null,inv=null,own=null;
    if(a!=='stickers'){const A=store['characters/'+data.animal].getObjectByName(bone.name).matrixWorld,b=new THREE.Box3();o.updateMatrix();o.updateMatrixWorld(true);const back=bone.matrixWorld.clone().invert();base.traverse(m=>{if(!m.isMesh)return;m.geometry.computeBoundingBox();b.union(m.geometry.boundingBox.clone().applyMatrix4(m.matrixWorld.clone().premultiply(back).premultiply(A)))});const c=b.getCenter(V()).sub(V(0,z.eyeY,z.deep));from=[Math.atan2(c.x,c.z),Math.atan2(c.y,Math.hypot(c.x,c.z))];seat=seatAt(z,...from)?.invert();own=o.matrix.clone().premultiply(A);inv=A.clone().invert()}
    pins[a]={o,set(q){
      drop();const p=q||ZERO;
      if(a==='stickers'){for(const[m,g]of raw)m.geometry=g;mould(a,base,z,p);if(movedBy(p))for(const[m]of raw)made.push(m.geometry);return}
      if(!seat)return;const to=movedBy(p)?seatAt(z,from[0]+p[0],from[1]+p[1]):null;const M=to?to.multiply(new THREE.Matrix4().makeTranslation(0,0,.01)).multiply(seat).multiply(own).premultiply(inv):own.clone().premultiply(inv);M.decompose(o.position,o.quaternion,o.scale);
    }};
    pins[a].set(data.move?.[a]);
  }
  return{
    root,hit,gear:()=>extras,touch,
    grab(ray){const p=touch(ray);if(!p)return null;let best=null,far=.24;for(const k in paint)for(const[,s]of paint[k]){const q=data.marks[k],d=Math.hypot(q[0]*s-p[0],q[1]+sag(sizeOf(data.animal),k)-p[1]);if(d<far){far=d;best=[k,s]}}return best},
    pinned:a=>pins[a]?.o,
    seize(rays){let best=null,far=1e9;for(const r of rays){for(const a in pins){const h=r.intersectObject(pins[a].o,true)[0];if(h&&h.distance<far){far=h.distance;best=a}}if(best)break}if(!best)return null;const was=data.move?.[best]||ZERO;return{a:best,was,at:null,q:was}},
    pull(g,ray){
      const v=touch(ray);if(!v)return g.q;
      if(!g.at){g.at=v;return g.q}g.q=reined(g.a,[g.was[0]+v[0]-g.at[0],g.was[1]+v[1]-g.at[1]]);pins[g.a].set(g.q);return g.q;
    },
    slide(k,p,v=data.markS?.[k]||0){if(k==='shade'){dim(v);return}for(const[o,s]of paint[k]||[])decalOf(sizeOf(data.animal),k,[p[0]*s,p[1]],o.geometry,markSize({markS:{[k]:v}},k))},
    gaze(p,y){to.gp=p;to.gy=y},
    look(d,hand){
      const k=JSON.stringify([d,hand]);if(k===shown||!ready(d))return;shown=k;
      for(const o of extras){o.removeFromParent();loose(o)}for(const m of trash){m.userData.print?.dispose();m.dispose()}extras=[];trash=[];pins={};bulbs=[];held=null;hold=null;skirted=false;gloom=null;glow=null;for(const k in paint)for(const[o]of paint[k])o.geometry.dispose();paint={};
      if(data?.animal!==d.animal){
        if(body){body.removeFromParent();loose(body)}Object.values(mats).forEach(m=>m.dispose());
        body=cloneSkinned(store['characters/'+d.animal]);rig.add(body);mats=ownMats(body);body.traverse(o=>{if(o.isMesh&&/^MAT_(Pattern|Stripe|Cheek)/.test(o.material.name))o.renderOrder=-3});
        const e=body.getObjectByName('Eyes'),over=(k,art,color)=>{const o=e.clone();o.material=mats[k]=e.material.clone();o.material.map=store[art];o.material.color.set(color);o.material.polygonOffset=true;o.material.polygonOffsetFactor=-2;o.renderOrder=2;e.parent.add(o);return o};
        tears=over('MAT_Tears','eyes_tears','#7cc4f4');fume=over('MAT_Fume','eyes_fume','#ee9591');vein=veinOf(d.animal).clone();body.getObjectByName('head').add(vein);vein.userData.at=vein.position.toArray();own={mouth:mats.MAT_Mouth.map};stain(mats.MAT_Eyes);for(const k of FOLLOW)if(mats[k])dye(mats[k]);
        for(const b of BENT){bones[b]=body.getObjectByName(b);own[b]=bones[b].quaternion.clone();cur[b]??=own[b].clone();goal[b]??=own[b].clone()}
        for(const k of['thighL','thighR'])legs[k]={cur:[0,0,0,1,1],goal:[0,0,0,1,1],...legs[k],own:bones[k].position.clone(),laps:[0,1].map(()=>{const b=new THREE.Bone();b.position.copy(bones[k].position);b.quaternion.copy(bones[k].quaternion);bones[k].parent.add(b);return b})};
        const z=sizeOf(d.animal);hit.scale.set(z.wide*2+.12,z.top,.8);hit.position.y=z.top/2;
      }
      data={...d};body.traverse(o=>{o.visible=!(bareOf(d)&&/^Head_(Pattern|Stripe)/.test(o.name))});vein.position.set(...vein.userData.at);paintFur(mats,d);
      for(const k in LAYERS){const n=wornOf(d,k),[c,p]=LAYERS[k];if(n!=='none')wear(fileOf(d,n),FIXED[n]||d[c]||'#ffffff',FIXED[n]?'plain':d[p]||'plain',k==='top'?UNDER[wornOf(d,'outer')]??.18:0)}
      if(collared(d))wear('sailorcollar',d.color,'plain',0);
      for(const a of d.acc)hang(a,d.accC[a],hand);lower();for(const k in d.marks||{})if(markOf(k))mark(k);
      if(d.acc.includes('backpack')&&['cat','lion','tiger'].includes(d.animal))body.traverse(o=>{if(/^Tail/.test(o.name)&&!o.isBone)o.visible=false});
      last=null;setFace();
    },
    face(f){face=f;setFace()},
    pose(p,q,side,hand){
      const was=tune;tune=DANCES.some(o=>o[0]===p)?[p,side,hand]:null;spot={...q};if(tune){tip=null;if(!was||was[0]!==p)last=null;return}if(was){at.ry=Math.atan2(Math.sin(at.ry),Math.cos(at.ry))}const v=moveOf(p);sq=0;tip=v.tip?Object.assign(new THREE.Euler(v.tip[0],v.tip[1]*(hand==='L'?-1:1),v.tip[2]*(hand==='L'?-1:1),'ZXY'),{in:v.tip[3]}):null;to.x=q.x;to.y=q.y+(v.y||0);to.z=q.z+(v.z||0);to.rx=v.rx||0;to.ry=side*(v.ry||0);to.rz=side*(v.rz||0);flap=v.flap||0;
      const k=p+side+hand;if(body&&k!==last){last=k;bend(v,hand,side);put()}
    },
    dance(t){
      if(!tune||!body)return;const[p,side,hand]=tune,v=moveOf(p,t),full=Math.PI*2;flap=0;last=null;sq=v.sq||0;
      to.x=spot.x+(v.x||0);to.y=spot.y+(v.y||0);to.z=spot.z;to.rx=0;to.ry=v.ry||0;to.rz=v.rz||0;while(at.ry-to.ry>Math.PI)at.ry-=full;while(to.ry-at.ry>Math.PI)at.ry+=full;bend(v,'R',1);
    },
    step(k){
      let far=0;for(const a in at){const d=to[a]-at[a];far=Math.max(far,Math.abs(d));at[a]+=d*k}if(far<.0008)Object.assign(at,to);
      if(body)for(const b of BENT){const d=cur[b].angleTo(goal[b]);far=Math.max(far,d);if(d<.0008)cur[b].copy(goal[b]);else cur[b].slerp(goal[b],k)}for(const l of Object.values(legs))l.goal.forEach((g,i)=>{const d=g-l.cur[i];far=Math.max(far,Math.abs(d));l.cur[i]=Math.abs(d)<.0008?g:l.cur[i]+d*k});
      put();return far>=.0008;
    },
    breathe(v,t){for(const[m,h,i]of bulbs){const a=t?Math.max(0,Math.sin(t/300-i*PI/2))**.6:.85;m.emissiveIntensity=.12+a*.95;h.opacity=.06+a*.6}if(glow){const a=t?.5+.5*Math.sin(t/420):.8;glow.m.emissiveIntensity=.45+a*.75;glow.halo.opacity=.28+a*.42;glow.stars.forEach((m,i)=>{const s=t?Math.max(0,Math.sin(t/380-i*2.1)):[.95,.8,.7][i];m.opacity=s*s})}rig.scale.set(1+v+sq*.6,1-v*.6-sq,1+v+sq*.6);swing=flap&&t?Math.sin(t/110)*.16:0;put()}
  };
}
