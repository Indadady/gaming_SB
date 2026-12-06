# -*- coding: utf-8 -*-
"""
추천 비중으로 유명인 DB 구축 + 위키 사진 전수검증
youtuber150 / sports200 / music200 / history150 / film150 / tech150
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "js" / "celebrities.js"
UA = {
    "User-Agent": "gaming_SB/1.0 (https://indadady.github.io/gaming_SB/; tourmaker.kr)",
    "Accept": "application/json",
}

# line: name|wiki|aliases_csv|diff|hint|lang
# lang default en

def parse_block(cat: str, text: str) -> list[dict]:
    rows = []
    for raw in text.strip().splitlines():
        raw = raw.strip()
        if not raw or raw.startswith("#"):
            continue
        parts = raw.split("|")
        if len(parts) < 5:
            raise ValueError(raw)
        name, wiki, aliases, diff, hint = parts[:5]
        lang = parts[5] if len(parts) > 5 else "en"
        rows.append({
            "name": name.strip(),
            "wiki": wiki.strip(),
            "aliases": [a.strip() for a in aliases.split(",") if a.strip()],
            "difficulty": diff.strip(),
            "hint": hint.strip().rstrip(".! "),
            "wikiLang": lang.strip(),
            "category": cat,
        })
    return rows


YOUTUBER = r"""
미스터비스트|MrBeast|mrbeast,mr beast|easy|거대한 도전과 기부 영상으로 세계적으로 유명한 유튜버예요
퓨디파이|PewDiePie|pewdiepie|easy|오랫동안 세계적 인기를 끈 전설적인 게임 유튜버예요
잭셉틱아이|Jacksepticeye|jacksepticeye|easy|초록 머리와 큰 목소리로 유명한 게임 유튜버예요
마크아이플라이어|Markiplier|markiplier|easy|공포 게임 리액션으로 유명한 미국 유튜버예요
아이쇼스피드|IShowSpeed|ishowspeed,speed|easy|축구 응원과 뜨거운 리액션으로 유명한 스트리머예요
카이세냇|Kai Cenat|kai cenat|easy|미국 대형 라이브 스트리밍 스타예요
닌자|Ninja (gamer)|ninja,tyler blevins|easy|포트나이트로 세계적 스타가 된 스트리머예요
듀드퍼펙트|Dude Perfect|dude perfect|easy|신기한 트릭샷 영상으로 유명한 팀 유튜버예요
드림|Dream (YouTuber)|dream,dream minecraft|easy|마인크래프트 맨헌트로 유명해진 유튜버예요
테크블레이드|Technoblade|technoblade|easy|분홍 돼지 스킨의 전설적 마인크래프트 유튜버예요
토미인닛|TommyInnit|tommyinnit|easy|영국 출신 마인크래프트 유튜버예요
조지노트파운드|GeorgeNotFound|georgenotfound|medium|드림팀과 함께하는 마인크래프트 유튜버예요
사프냅|Sapnap|sapnap|medium|드림팀 소속 마인크래프트 유튜버예요
윌버숯|Wilbur Soot|wilbur soot|medium|음악과 마인크래프트로 유명한 유튜버예요
터브보|Tubbo|tubbo|medium|드림SMP로 유명한 마인크래프트 유튜버예요
슈라우드|Shroud|shroud|easy|FPS 실력이 뛰어난 전설적 게임 스트리머예요
포키메인|Pokimane|pokimane|easy|게임 라이브로 유명한 여성 스트리머예요
발키리|Valkyrae|valkyrae|easy|게임·토크 라이브로 유명한 스트리머예요
팀더택맨|TimTheTatman|timthetatman|easy|웃긴 리액션 라이브로 유명한 스트리머예요
소다팝핀|Sodapoppin|sodapoppin|medium|오래 활동한 대형 트위치 스트리머예요
에스몽골드|Asmongold|asmongold|medium|MMORPG·리액션으로 유명한 스트리머예요
닥디스리스펙트|Dr DisRespect|dr disrespect|medium|독특한 캐릭터로 유명한 게임 스트리머예요
티포|Tfue|tfue|medium|포트나이트로 유명해진 스트리머예요
리리피치|LilyPichu|lilypichu|medium|그림·게임·노래로 유명한 스트리머예요
마이클리브스|Michael Reeves|michael reeves|medium|엉뚱한 로봇·코딩 실험으로 유명한 유튜버예요
라이너스텍팁스|Linus Tech Tips|linus tech tips|easy|컴퓨터·테크 리뷰로 유명한 유튜브 채널이에요
마퀘스브라운리|Marques Brownlee|mkbhd|easy|스마트폰 리뷰로 세계적인 테크 유튜버예요
언박스테라피|Unbox Therapy|unbox therapy|medium|언박싱 리뷰로 유명한 유튜버예요
케이에스아이|KSI|ksi|easy|유튜브·복싱·음악으로 유명한 영국 크리에이터예요
로건폴|Logan Paul|logan paul|medium|유튜브에서 시작해 복싱으로도 유명한 크리에이터예요
제이크폴|Jake Paul|jake paul|medium|유튜브·복싱으로 유명한 크리에이터예요
라이크나스티아|Like Nastya|like nastya|easy|어린이 콘텐츠로 세계적으로 유명한 키즈 유튜버예요
블리피|Blippi|blippi|easy|어린이 놀이·교육 영상으로 유명한 키즈 유튜버예요
코코멜론|Cocomelon|cocomelon|easy|아기·어린이 동요 애니메이션으로 유명한 채널이에요
예스티어리|Yes Theory|yes theory|medium|도전과 모험 콘텐츠로 유명한 유튜브 팀이에요
하우투베이직|HowToBasic|howtobasic|medium|요리인 척하다 난장판이 되는 코미디 유튜버예요
스모시|Smosh|smosh|medium|스케치 코미디로 오래된 인기를 가진 유튜브 팀이에요
엠마챔버레인|Emma Chamberlain|emma chamberlain|medium|브이로그로 유명한 라이프스타일 유튜버예요
데이비드도브릭|David Dobrik|david dobrik|medium|짧은 브이로그 스타일로 유명해진 유튜버예요
대니곤잘레스|Danny Gonzalez|danny gonzalez|medium|웃긴 코멘터리 영상으로 유명한 유튜버예요
드류굿엔|Drew Gooden|drew gooden|medium|코미디 코멘터리로 유명한 유튜버예요
오딘스아웃|TheOdd1sOut|theodd1sout|easy|웃긴 애니 스토리로 유명한 유튜버예요
제이든애니|Jaiden Animations|jaiden animations|easy|애니 스토리 영상으로 유명한 유튜버예요
잠뜰|잠뜰|jamddul|easy|마인크래프트 콘텐츠로 유명한 한국 유튜버예요|ko
도티|도티|dotty|easy|마인크래프트로 유명한 한국 유튜버예요|ko
허팝|허팝|heopop|easy|실험·장난감 영상으로 유명한 한국 유튜버예요|ko
침착맨|침착맨|chimchakman|easy|토크·예능형 영상으로 유명한 한국 유튜버예요|ko
주호민|주호민|juho|medium|웹툰 작가이자 예능형 유튜브로도 유명해요|ko
곽튜브|곽튜브|gwaktube|easy|여행 브이로그로 유명한 한국 유튜버예요|ko
빠니보틀|빠니보틀|ppanibottle|easy|세계 여행 콘텐츠로 유명한 한국 유튜버예요|ko
영국남자|영국남자|korean englishman|easy|한국과 영국 문화를 소개하는 유명 유튜브 채널이에요|ko
흔한남매|흔한남매|common brother sister|easy|남매의 일상 코미디로 유명한 한국 유튜브예요|ko
보겸|보겸|bokyem|easy|예능형 콘텐츠로 유명한 한국 유튜버예요|ko
감스트|감스트|gamst|easy|축구 반응 방송으로 유명한 한국 크리에이터예요|ko
슛포러브|슛포러브|shoot for love|easy|축구 콘텐츠로 유명한 한국 유튜브 채널이에요|ko
쯔양|쯔양|tzuyang|easy|대식가 먹방으로 유명한 한국 유튜버예요|ko
김이브|김이브|kimeve|medium|토크·예능 콘텐츠로 유명한 한국 유튜버예요|ko
이사배|이사배|ssapbee|medium|메이크업 아티스트 유튜버예요|ko
띠예|띠예|ddieye|medium|뷰티·메이크업으로 유명한 한국 유튜버예요|ko
대도서관|대도서관|great library|easy|게임 실황으로 오래 사랑받은 한국 유튜버예요|ko
우왁굳|우왁굳|woowakgood|easy|마인크래프트·버츄얼 콘텐츠로 유명한 스트리머예요|ko
풍월량|풍월량|pungwolryang|medium|게임 스트리밍으로 유명한 한국 스트리머예요|ko
김블루|김블루|kimblue|medium|배틀그라운드 등으로 유명한 게임 유튜버예요|ko
괴물쥐|괴물쥐|monster mouse|medium|배틀그라운드로 유명한 게임 스트리머예요|ko
워크맨|워크맨|workman|easy|직업 체험 예능으로 유명한 유튜브 채널이에요|ko
피식대학|피식대학|psick university|easy|스케치 코미디로 유명한 유튜브 채널이에요|ko
숏박스|숏박스|shortbox|easy|짧은 코미디 스케치로 유명한 유튜브예요|ko
조코딩|조코딩|jocoding|medium|코딩과 AI를 쉽게 알려주는 유튜버예요|ko
잇섭|잇섭|itseb|easy|전자기기 리뷰로 유명한 한국 유튜버예요|ko
핑크퐁|핑크퐁|pinkfong|easy|아기상어로 세계적 히트를 낸 한국 키즈 콘텐츠예요|ko
뜨뜨깜깜|뜨뜨깜깜|tteutteukkamkkam|medium|여행 브이로그로 유명한 한국 유튜버예요|ko
릴파|릴파|lilpa|medium|이세계 아이돌·스트리밍으로 유명한 크리에이터예요|ko
주르르|주르르|jururu|medium|이세계 아이돌로 유명한 스트리머예요|ko
고세구|고세구|gosegu|medium|이세계 아이돌로 유명한 스트리머예요|ko
아이네|아이네|ine|medium|이세계 아이돌로 유명한 스트리머예요|ko
비챤|비챤|vichan|medium|이세계 아이돌로 유명한 스트리머예요|ko
철면수심|철면수심|iron mask streamer|hard|게임·예능 스트리밍으로 유명한 크리에이터예요|ko
케인스트리머|케인|kane streamer|hard|예능형 스트리밍으로 유명한 한국 스트리머예요|ko
악어스트리머|악어|alligator streamer|hard|게임 스트리밍으로 유명한 한국 크리에이터예요|ko
씨제이|Cocomelon|cocomelon kids|easy|어린이 동요로 세계적으로 유명한 키즈 채널이에요
스티브미인크|Steve (Minecraft)|steve,스티브|easy|마인크래프트의 기본 캐릭터예요
로블록스|Roblox|roblox|easy|아이들이 많이 즐기는 게임 플랫폼이에요
마인크래프트|Minecraft|minecraft|easy|블록으로 세상을 만드는 세계적 게임이에요
크래프톤배그|PUBG: Battlegrounds|battlegrounds,배그|medium|배틀로얄 게임으로 세계적으로 유명해요
포트나이트|Fortnite|fortnite|easy|건축과 전투가 합쳐진 인기 배틀로얄 게임이에요
"""

SPORTS = r"""
손흥민|손흥민|son heung-min,흥민,쏘니|easy|영국 토트넘에서 뛰는 한국 축구 슈퍼스타예요|ko
이강인|이강인|lee kangin,강인|easy|유럽 빅클럽에서 뛰는 한국 축구 미드필더예요|ko
김민재|김민재 (1996년생 축구 선수)|kim min-jae|easy|바이에른 뮌헨의 한국 수비수예요|ko
황희찬|황희찬|hwang hee-chan|easy|울버햄튼에서 뛰는 한국 공격수예요|ko
박지성|박지성|park ji-sung|easy|맨유에서 활약한 한국 축구 레전드예요|ko
차범근|차범근|cha bum-kun,차붐|medium|분데스리가 전설의 한국 축구 선수예요|ko
김연아|김연아|yuna kim|easy|피겨 올림픽 금메달리스트예요|ko
김연경|김연경|kim yeon-koung|easy|배구 여제로 불리는 한국 선수예요|ko
류현진|류현진|hyun-jin ryu|medium|MLB에서도 활약한 한국 왼손 투수예요|ko
이승엽|이승엽|lee seung-yuop|easy|국민타자로 불린 홈런왕이에요|ko
오타니 쇼헤이|Shohei Ohtani|ohtani,쇼헤이|easy|투타 겸업의 야구 슈퍼스타예요
이세돌|이세돌|lee sedol|easy|알파고와 대국한 바둑 기사예요|ko
신진서|신진서|shin jin-seo|medium|세계 바둑 최정상급 기사예요|ko
박태환|박태환|park tae-hwan|medium|수영 올림픽 금메달리스트예요|ko
안산|안산 (양궁 선수)|an san|medium|양궁 올림픽 다관왕 선수예요|ko
메시|Lionel Messi|messi,리오넬 메시|easy|아르헨티나 축구 전설이자 월드컵 우승 스타예요
호날두|Cristiano Ronaldo|ronaldo,cr7|easy|포르투갈 축구 스타로 SIUUU 세레머니가 유명해요
음바페|Kylian Mbappé|mbappe|easy|프랑스의 초고속 축구 슈퍼스타예요
홀란|Erling Haaland|haaland|easy|맨시티의 골게터 공격수예요
네이마르|Neymar|neymar|easy|브라질 드리블 마법사 축구선수예요
살라|Mohamed Salah|salah|easy|리버풀의 이집트 출신 윙어예요
케인|Harry Kane|harry kane|easy|잉글랜드 대표 스트라이커예요
벨링엄|Jude Bellingham|bellingham|easy|레알 마드리드의 잉글랜드 미드필더예요
야말|Lamine Yamal|yamal|easy|바르셀로나의 초신성 윙어예요
비니시우스|Vinícius Júnior|vinicius|easy|레알 마드리드의 브라질 윙어예요
드브라위너|Kevin De Bruyne|de bruyne|medium|맨시티의 벨기에 플레이메이커예요
모드리치|Luka Modrić|modric|medium|크로아티아·레알의 미드필더 레전드예요
펠레|Pelé|pele|easy|브라질 축구 황제로 불리는 전설이에요
마라도나|Diego Maradona|maradona|easy|아르헨티나 축구의 전설이에요
지단|Zinedine Zidane|zidane|medium|프랑스 축구 레전드이자 감독이에요
로날디뉴|Ronaldinho|ronaldinho|easy|브라질의 마법 드리블러예요
베컴|David Beckham|beckham|easy|잉글랜드 축구·패션 아이콘이에요
레반도프스키|Robert Lewandowski|lewandowski|medium|폴란드 출신 세계적 스트라이커예요
마이클조던|Michael Jordan|jordan,mj|easy|NBA 농구 황제예요
르브론|LeBron James|lebron|easy|NBA 슈퍼스타 킹 제임스예요
커리|Stephen Curry|curry|easy|3점 슛의 마법사예요
코비|Kobe Bryant|kobe|easy|레이커스의 블랙맘바예요
듀란트|Kevin Durant|kd|medium|NBA 득점 머신이에요
야니스|Giannis Antetokounmpo|giannis|medium|밀워키의 그리스 프릭이에요
돈치치|Luka Dončić|doncic|medium|유럽 출신 NBA 슈퍼스타예요
요키치|Nikola Jokić|jokic|medium|덴버의 MVP 센터예요
웸반야마|Victor Wembanyama|wembanyama|easy|초장신 NBA 신성이에요
세레나|Serena Williams|serena|easy|테니스 여제예요
페더러|Roger Federer|federer|easy|우아한 플레이의 테니스 황제예요
나달|Rafael Nadal|nadal|easy|클레이의 왕 테니스 선수예요
조코비치|Novak Djokovic|djokovic|easy|그랜드슬램 최강급 테니스 선수예요
볼트|Usain Bolt|bolt|easy|세계 최속 스프린터예요
펠프스|Michael Phelps|phelps|easy|올림픽 최다 금메달 수영 선수예요
우즈|Tiger Woods|woods|easy|골프 황제예요
바일스|Simone Biles|biles|medium|체조 여제예요
베르스타펜|Max Verstappen|verstappen|easy|F1 월드챔피언이에요
해밀턴|Lewis Hamilton|hamilton|easy|F1 전설 드라이버예요
알리|Muhammad Ali|ali|easy|복싱 전설이에요
타이슨|Mike Tyson|tyson|easy|무시무시한 펀치의 복싱 스타예요
페이커|Faker|이상혁,faker|easy|LoL 세계 최강 프로게이머예요|ko
쇼메이커|ShowMaker|showmaker|hard|LoL 프로게이머예요
캐니언|Canyon (gamer)|canyon|hard|LoL 정글 프로게이머예요
제우스롤|Zeus (gamer)|zeus t1|hard|T1의 LoL 탑 라이너예요
케리아|Keria|keria|hard|T1의 LoL 서포터예요
구마유시|Gumayusi|gumayusi|hard|T1의 LoL ADC예요
오너|Oner|oner|hard|T1의 LoL 정글러예요
쵸비|Chovy|chovy|hard|LoL 미드 프로게이머예요
조규성|조규성|cho gue-sung|medium|월드컵 헤딩골로 유명해진 한국 공격수예요|ko
정우영축구|정우영|jung woo-young|hard|한국 축구 미드필더예요|ko
김승규|김승규|kim seung-gyu|hard|한국 축구 골키퍼예요|ko
추신수|추신수|shin-soo choo|medium|MLB에서 활약한 한국 타자예요|ko
박찬호|박찬호|chan-ho park|medium|MLB 한국인 선발 선구자예요|ko
서장훈|서장훈|seo jang-hoon|easy|농구 선수 출신 예능인예요|ko
허재|허재|hur jae|medium|농구대통령으로 불린 레전드예요|ko
노이어|Manuel Neuer|neuer|medium|독일 골키퍼 레전드예요
부폰|Gianluigi Buffon|buffon|hard|이탈리아 골키퍼 레전드예요
람|Philipp Lahm|lahm|hard|독일 풀백 레전드예요
이니에스타|Andrés Iniesta|iniesta|medium|바르사·스페인 미드 레전드예요
사비|Xavi|xavi|medium|바르사·스페인 미드 레전드이자 감독이에요
라모스|Sergio Ramos|ramos|medium|스페인 수비 레전드예요
카시야스|Iker Casillas|casillas|hard|스페인 골키퍼 레전드예요
루니|Wayne Rooney|rooney|medium|맨유·잉글랜드 스트라이커예요
앙리|Thierry Henry|henry|medium|아스널 레전드 공격수예요
드록바|Didier Drogba|drogba|medium|첼시의 코트디부아르 스트라이커예요
이브라히모비치|Zlatan Ibrahimović|zlatan|medium|스웨덴의 카리스마 스트라이커예요
그리즈만|Antoine Griezmann|griezmann|medium|프랑스 공격수예요
사카|Bukayo Saka|saka|medium|아스널의 잉글랜드 윙어예요
포든|Phil Foden|foden|medium|맨시티의 잉글랜드 미드필더예요
페드리|Pedri|pedri|medium|바르셀로나 미드필더예요
가비|Gavi|gavi|medium|바르셀로나 미드필더예요
로드리|Rodri|rodri|medium|맨시티·스페인 수비형 미드예요
알카라스|Carlos Alcaraz|alcaraz|medium|스페인 테니스 신성예요
나오미오사카|Naomi Osaka|osaka|medium|테니스 그랜드슬램 우승 선수예요
르클레르|Charles Leclerc|leclerc|medium|페라리 F1 드라이버예요
노리스|Lando Norris|norris|medium|맥라렌 F1 드라이버예요
세나|Ayrton Senna|senna|hard|F1 전설 브라질 드라이버예요
슈마허|Michael Schumacher|schumacher|medium|F1 7회 챔피언이에요
맥그리거|Conor McGregor|mcgregor|medium|UFC 스타예요
메이웨더|Floyd Mayweather Jr.|mayweather|medium|무패 복싱 챔피언이에요
베이브루스|Babe Ruth|babe ruth|medium|야구 홈런 전설이에요
마이크트라우트|Mike Trout|trout|hard|MLB 외야 스타예요
스테프커리2|Stephen Curry|steph curry|easy|골든스테이트 3점 스페셜리스트예요
샤킬오닐|Shaquille O'Neal|shaq|easy|NBA 센터 레전드예요
매직존슨|Magic Johnson|magic johnson|medium|레이커스 포인트가드 전설이에요
래리버드|Larry Bird|larry bird|hard|셀틱스 전설이에요
팀던컨|Tim Duncan|tim duncan|hard|스퍼스 빅맨 레전드예요
"""

# Continue in next part of file - music, history, film, tech - then main()
MUSIC = r"""
BTS|BTS|방탄소년단,bts|easy|세계적인 7인조 K-pop 그룹이에요
RM|RM (musician)|김남준,남준|easy|BTS 리더이자 래퍼예요
진|Jin|김석진,jin|easy|BTS 비주얼 멤버예요
슈가|Suga|민윤기,suga|medium|BTS 래퍼이자 Agust D예요
제이홉|J-Hope|정호석,j-hope|easy|BTS 메인댄서예요
지민|Jimin|박지민,jimin|easy|BTS 메인댄서·보컬이에요
뷔|V (singer)|김태형,태형|easy|BTS 멤버로 독특한 보이스가 유명해요
정국|Jungkook|전정국,jungkook|easy|BTS 막내 만능 보컬이에요
블랙핑크|Blackpink|blackpink,블핑|easy|YG 4인조 걸그룹이에요
제니|Jennie|김제니,jennie|easy|블랙핑크 멤버이자 솔로 가수예요
리사|Lisa (rapper)|lalisa,lisa|easy|블랙핑크 메인댄서예요
로제|Rosé|rose,박채영|easy|블랙핑크 메인보컬이에요
지수|Jisoo|김지수,jisoo|easy|블랙핑크 멤버이자 배우예요
아이유|IU|이지은,iu|easy|밤편지로 유명한 가수·배우예요|ko
뉴진스|NewJeans|newjeans|easy|Attention, Ditto로 뜬 걸그룹이에요
민지|Minji (singer)|김민지|easy|뉴진스 멤버예요
하니|Hanni|hanni|easy|뉴진스 멤버예요
다니엘NJ|Danielle (singer)|danielle|easy|뉴진스 멤버예요
해린|Haerin|강해린|easy|뉴진스 멤버예요
혜인|Hyein|이혜인|medium|뉴진스 막내예요
에스파|Aespa|aespa|easy|메타버스 콘셉트의 SM 걸그룹이에요
카리나|Karina (South Korean singer)|karina|easy|에스파 리더예요
윈터|Winter (singer)|winter|easy|에스파 멤버예요
지젤|Giselle (singer)|giselle|medium|에스파 래퍼예요
닝닝|Ningning|ningning|medium|에스파 보컬예요
아이브|Ive (group)|ive|easy|장원영·안유진이 있는 걸그룹이에요
장원영|Jang Won-young|원영|easy|아이브 센터예요
안유진|An Yu-jin|유진|easy|아이브 리더예요
르세라핌|Le Sserafim|le sserafim|easy|하이브 걸그룹이에요
트와이스|Twice|twice|easy|TT로 유명한 JYP 걸그룹이에요
나연|Nayeon|임나연|easy|트와이스 멤버예요
지효|Jihyo|박지효|easy|트와이스 리더예요
사나|Sana (singer)|sana|easy|트와이스 멤버예요
모모|Momo (singer)|momo|easy|트와이스 메인댄서예요
쯔위|Tzuyu|tzuyu|easy|트와이스 막내예요
세븐틴|Seventeen (South Korean band)|svt|easy|13인조 보이그룹이에요
스트레이키즈|Stray Kids|스키즈|easy|자체 제작 무대의 보이그룹이에요
필릭스|Felix (rapper)|felix|easy|낮은 목소리의 스키즈 멤버예요
아이들|G)I-dle|(여자)아이들,gidle|easy|자체 프로듀싱 걸그룹이에요
소연|Jeon So-yeon|전소연|easy|아이들 리더·프로듀서예요
레드벨벳|Red Velvet (group)|red velvet|easy|SM 걸그룹이에요
아이린|Irene (singer)|irene|easy|레드벨벳 리더예요
웬디|Wendy (singer)|wendy|easy|레드벨벳 메인보컬이에요
엑소|Exo|exo|easy|SM 보이그룹이에요
백현|Baekhyun|baekhyun|easy|엑소 멤버·솔로 가수예요
디오|D.O. (singer)|도경수|easy|엑소 멤버·배우예요
싸이|Psy|강남스타일,psy|easy|강남스타일 가수예요|ko
지드래곤|G-Dragon|권지용,gd|easy|빅뱅 리더·패션 아이콘이에요|ko
임영웅|임영웅|lim young-woong|easy|트로트 스타 가수예요|ko
테일러|Taylor Swift|taylor swift|easy|Eras Tour의 팝 슈퍼스타예요
마이클잭슨|Michael Jackson|michael jackson|easy|팝의 왕예요
비틀즈|The Beatles|beatles|easy|영국 전설 록 밴드예요
비욘세|Beyoncé|beyonce|easy|팝·R&B 여왕예요
아리아나|Ariana Grande|ariana|easy|고음의 미국 팝 디바예요
저스틴비버|Justin Bieber|bieber|easy|캐나다 출신 팝 스타예요
에드시런|Ed Sheeran|ed sheeran|easy|기타 팝의 영국 가수예요
아델|Adele|adele|easy|Hello로 유명한 영국 디바예요
빌리|Billie Eilish|billie|easy|독특한 음색의 미국 팝스타예요
퀸|Queen (band)|queen|easy|보헤미안 랩소디 밴드예요
프레디|Freddie Mercury|freddie mercury|easy|퀸의 전설 보컬예요
리한나|Rihanna|rihanna|easy|바베이도스 출신 팝 스타예요
브루노|Bruno Mars|bruno mars|easy|춤·노래 만능 팝 스타예요
레이디가가|Lady Gaga|lady gaga|easy|독특한 무대의 팝 아티스트예요
듀아리파|Dua Lipa|dua lipa|easy|영국 팝 스타예요
해리스타일스|Harry Styles|harry styles|easy|원디렉션 출신 솔로 가수예요
셀린디온|Céline Dion|celine dion|easy|타이타닉 OST 가수예요
위켄드|The Weeknd|the weeknd|medium|Blinding Lights 가수예요
드레이크|Drake (musician)|drake|easy|캐나다 래퍼·가수예요
콜드플레이|Coldplay|coldplay|easy|Yellow로 유명한 영국 밴드예요
마룬5|Maroon 5|maroon 5|easy|미국 팝록 밴드예요
샤키라|Shakira|shakira|easy|콜롬비아 팝 스타예요
브리트니|Britney Spears|britney|easy|팝 프린세스예요
엘비스|Elvis Presley|elvis|easy|록큰롤의 왕예요
보아|BoA|권보아|medium|K-pop 여왕으로 불린 가수예요|ko
태연|Taeyeon|김태연|easy|소녀시대 메인보컬이에요|ko
화사|Hwasa|안혜진|easy|마마무 멤버·솔로 가수예요|ko
악동뮤지션|AKMU|악뮤|easy|남매 듀오 가수예요|ko
이찬혁|Lee Chan-hyuk|이찬혁|medium|악동뮤지션의 형예요|ko
이수현악뮤|Lee Suhyun|이수현|medium|악동뮤지션의 동생예요|ko
방찬|Bang Chan|bang chan|medium|스트레이 키즈 리더예요
현진스키즈|Hyunjin|황현진|medium|스트레이 키즈 멤버예요
수빈TXT|Soobin|최수빈|medium|TXT 리더예요
연준|Yeonjun|최연준|medium|TXT 멤버예요
희승|Heeseung|이희승|medium|엔하이픈 멤버예요
정원|Jungwon|양정원|medium|엔하이픈 리더예요
카즈하|Kazuha|나카무라 카즈하|medium|르세라핌 멤버·발레 출신이에요
채원|Kim Chaewon|김채원|medium|르세라핌 리더예요
원우|Wonwoo|전원우|medium|세븐틴 멤버예요
민규|Mingyu|김민규|medium|세븐틴 비주얼 멤버예요
호시|Hoshi (singer)|권순영|medium|세븐틴 퍼포먼스 리더예요
"""

HISTORY = r"""
세종대왕|세종대왕|세종,이도|easy|한글을 만든 조선의 위대한 왕이에요|ko
이순신|이순신|충무공|easy|거북선으로 나라를 지킨 명장이에요|ko
유관순|유관순|yu gwansun|easy|3·1 운동의 독립운동가예요|ko
안중근|안중근|ahn jung-geun|easy|하얼빈 의거의 독립운동가예요|ko
김구|김구|백범|medium|임시정부를 이끈 독립운동가예요|ko
윤동주|윤동주|yun dong-ju|medium|하늘과 바람과 별과 시의 시인이에요|ko
광개토대왕|광개토대왕|담덕|medium|고구려의 정복 군주예요|ko
장영실|장영실|jang yeong-sil|easy|조선의 과학자·발명가예요|ko
허준|허준|heo jun|easy|동의보감으로 유명한 의학자예요|ko
신사임당|신사임당|shin saimdang|medium|오만원권의 조선 예술가예요|ko
아인슈타인|Albert Einstein|einstein|easy|상대성 이론의 물리학자예요
뉴턴|Isaac Newton|newton|easy|만유인력으로 유명한 과학자예요
마리퀴리|Marie Curie|curie|easy|방사능 연구로 노벨상을 받은 과학자예요
호킹|Stephen Hawking|hawking|easy|우주·블랙홀을 연구한 물리학자예요
테슬라|Nikola Tesla|nikola tesla|easy|전기 기술의 선구자 발명가예요
에디슨|Thomas Edison|edison|easy|전구를 실용화한 발명가예요
다빈치|Leonardo da Vinci|da vinci|easy|모나리자를 그린 르네상스 천재예요
고흐|Vincent van Gogh|van gogh|easy|별이 빛나는 밤의 화가예요
피카소|Pablo Picasso|picasso|easy|현대미술 거장 화가예요
모네|Claude Monet|monet|medium|인상파 화가예요
미켈란젤로|Michelangelo|michelangelo|medium|시스티나 천장화의 거장이에요
갈릴레오|Galileo Galilei|galileo|medium|지동설을 지지한 과학자예요
다윈|Charles Darwin|darwin|medium|진화론의 생물학자예요
튜링|Alan Turing|turing|hard|컴퓨터 과학의 아버지예요
베토벤|Ludwig van Beethoven|beethoven|easy|운명 교향곡의 작곡가예요
모차르트|Wolfgang Amadeus Mozart|mozart|easy|천재 클래식 작곡가예요
바흐|Johann Sebastian Bach|bach|medium|바로크 음악의 거장이에요
쇼팽|Frédéric Chopin|chopin|medium|피아노의 시인 작곡가예요
간디|Mahatma Gandhi|gandhi|easy|인도의 비폭력 독립운동가예요
마틴루터킹|Martin Luther King Jr.|mlk|easy|미국의 인권 운동가예요
만델라|Nelson Mandela|mandela|medium|남아공 인권·대통령이에요
나폴레옹|Napoleon|napoleon|easy|프랑스 황제예요
클레오파트라|Cleopatra|cleopatra|easy|고대 이집트 여왕예요
카이사르|Julius Caesar|caesar|medium|로마의 장군·정치가예요
알렉산더|Alexander the Great|alexander|medium|고대의 정복 군주예요
링컨|Abraham Lincoln|lincoln|medium|노예해방의 미국 대통령이에요
워싱턴|George Washington|washington|medium|미국 초대 대통령이에요
처칠|Winston Churchill|churchill|hard|2차대전 시기 영국 총리예요
잔다르크|Joan of Arc|joan of arc|medium|프랑스의 영웅 소녀예요
공자|Confucius|공자|easy|중국의 대표 사상가예요
부처|Gautama Buddha|부처|easy|불교의 창시자예요
셰익스피어|William Shakespeare|shakespeare|easy|햄릿을 쓴 영국 대문호예요
톨스토이|Leo Tolstoy|tolstoy|hard|전쟁과 평화의 작가예요
도스토옙스키|Fyodor Dostoevsky|dostoevsky|hard|죄와 벌의 작가예요
JK롤링|J. K. Rowling|rowling|easy|해리포터 작가예요
아카사크리스티|Agatha Christie|agatha|medium|추리소설의 여왕예요
코난도일|Arthur Conan Doyle|conan doyle|medium|셜록 홈즈의 작가예요
한강작가|Han Kang|한강|medium|채식주의자의 한국 작가예요|ko
무라카미|Haruki Murakami|murakami|medium|노르웨이의 숲 작가예요
닐암스트롱|Neil Armstrong|armstrong|easy|달에 처음 간 우주비행사예요
이정모아님|Isaac Asimov|asimov|hard|로봇·SF 소설의 거장이에요
호머|Homer|homer|hard|일리아스·오디세이아의 시인으로 전해져요
소크라테스|Socrates|socrates|medium|고대 그리스 철학자예요
플라톤|Plato|plato|medium|고대 그리스 철학자예요
아리스토텔레스|Aristotle|aristotle|medium|고대 그리스 철학자예요
진시황|Qin Shi Huang|진시황|easy|중국 첫 황제예요
칭기즈칸|Genghis Khan|genghis|easy|몽골 제국을 세운 정복자예요
클레오|Cleopatra|egypt queen|easy|이집트를 다스린 유명한 여왕이에요
헬렌켈러|Helen Keller|helen keller|medium|시각·청각 장애를 이겨낸 인권 운동가예요
플로렌스노이팅게일|Florence Nightingale|nightingale|medium|근대 간호의 선구자예요
라이트형제|Wright brothers|wright|easy|비행기를 실용화한 형제예요
에디슨2|Thomas Edison|thomas alva edison|easy|발명왕으로 불리는 인물이에요
벨|Alexander Graham Bell|bell|medium|전화를 발명한 사람이에요
노벨|Alfred Nobel|nobel|medium|노벨상을 만든 인물예요
파스퇴르|Louis Pasteur|pasteur|medium|세균과 백신을 연구한 과학자예요
멘델|Gregor Mendel|mendel|hard|유전 법칙를 발견한 과학자예요
코페르니쿠스|Nicolaus Copernicus|copernicus|hard|지동설을 주장한 천문학자예요
케플러|Johannes Kepler|kepler|hard|행성 운동 법칙를 찾은 천문학자예요
패러데이|Michael Faraday|faraday|hard|전자기학의 중요 과학자예요
맥스웰|James Clerk Maxwell|maxwell|hard|전자기 이론의 물리학자예요
러더퍼드|Ernest Rutherford|rutherford|hard|원자 구조를 연구한 과학자예요
퀴리부인2|Marie Curie|marie skłodowska|easy|여성 최초 노벨상 수상자 과학자예요
"""

FILM = r"""
마동석|마동석|don lee|easy|범죄도시의 마석도 형사 배우예요|ko
공유|공유|gong yoo|easy|도깨비·오징어게임 배우예요|ko
이정재|이정재|lee jung-jae|easy|오징어게임 기훈 역 배우예요|ko
정호연|정호연|jung ho-yeon|medium|오징어게임 강새벽 역이에요|ko
박서준|박서준|park seo-joon|easy|이태원 클라쓰 배우예요|ko
박보검|박보검|park bo-gum|easy|응답하라 1988 배우예요|ko
송중기|송중기|song joong-ki|easy|태양의 후예 배우예요|ko
현빈|현빈|hyun bin|easy|사랑의 불시착 배우예요|ko
손예진|손예진|son ye-jin|easy|사랑의 불시착 배우예요|ko
김수현|김수현|kim soo-hyun|easy|드라마 스타 배우예요|ko
송혜교|송혜교|song hye-kyo|easy|태양의 후예 배우예요|ko
이병헌|이병헌|lee byung-hun|easy|한국 대표 배우예요|ko
송강호|송강호|song kang-ho|medium|기생충 배우예요|ko
봉준호|봉준호|bong joon-ho|easy|기생충 감독이에요|ko
박찬욱|박찬욱|park chan-wook|medium|올드보이 감독이에요|ko
황동혁|황동혁|hwang dong-hyuk|easy|오징어게임 감독이에요|ko
미야자키|Hayao Miyazaki|miyazaki|easy|지브리 거장 감독이에요
월트디즈니|Walt Disney|disney|easy|디즈니의 창립자예요
톰크루즈|Tom Cruise|tom cruise|easy|미션 임파서블 배우예요
디카프리오|Leonardo DiCaprio|dicaprio|easy|타이타닉·오스카 배우예요
다우니주니어|Robert Downey Jr.|rdj|easy|아이언맨 배우예요
톰홀랜드|Tom Holland|tom holland|easy|스파이더맨 배우예요
젠데이아|Zendaya|zendaya|easy|마블·드라마 배우예요
마고로비|Margot Robbie|margot robbie|easy|바비 배우예요
레이놀즈|Ryan Reynolds|ryan reynolds|easy|데드풀 배우예요
드웨인존슨|Dwayne Johnson|therock|easy|더 록 배우예요
윌스미스|Will Smith|will smith|easy|맨인블랙 배우예요
조니뎁|Johnny Depp|johnny depp|easy|잭 스패로우 배우예요
엠마왓슨|Emma Watson|emma watson|easy|헤르미온느 배우예요
래드클리프|Daniel Radcliffe|daniel radcliffe|easy|해리포터 배우예요
크리스에반스|Chris Evans|chris evans|easy|캡틴 아메리카 배우예요
헴스워스|Chris Hemsworth|chris hemsworth|easy|토르 배우예요
스칼렛|Scarlett Johansson|scarlett|easy|블랙 위도우 배우예요
키아누|Keanu Reeves|keanu|easy|매트릭스·존윅 배우예요
브래드피트|Brad Pitt|brad pitt|easy|할리우드 배우예요
졸리|Angelina Jolie|angelina jolie|easy|툼레이더 배우예요
스티븐스필버그|Steven Spielberg|spielberg|easy|쥬라기공원 거장 감독이에요
제임스카메론|James Cameron|james cameron|easy|타이타닉·아바타 감독이에요
놀란|Christopher Nolan|nolan|medium|인셉션·오펜하이머 감독이에요
피카츄|Pikachu|pikachu|easy|노란 전기 포켓몬이에요
마리오|Mario|mario|easy|닌텐도 배관공 히어로예요
루피|Monkey D. Luffy|luffy|easy|원피스 해적왕 지망생이에요
나루토|Naruto Uzumaki|naruto|easy|닌자 애니 주인공이에요
손오공|Goku|songoku|easy|드래곤볼 주인공이에요
엘사|Elsa (Frozen)|elsa|easy|겨울왕국 여왕이에요
미키|Mickey Mouse|mickey|easy|디즈니 대표 캐릭터예요
해리포터|Harry Potter|harry potter|easy|호그와트 마법사 소년이에요
스파이더맨|Spider-Man|spiderman|easy|거미 능력 마블 히어로예요
아이언맨|Iron Man|ironman|easy|갑옷 히어로 토니 스타크예요
배트맨|Batman|batman|easy|박쥐 히어로예요
슈퍼맨|Superman|superman|easy|망토 슈퍼히어로예요
도라에몽|Doraemon|도라에몽|easy|비밀 도구 고양이 로봇이에요|ko
짱구|Crayon Shin-chan|신짱구|easy|장난꾸러기 유치원생 캐릭터예요|ko
코난|Detective Conan|명탐정 코난|easy|소년 탐정 애니 주인공이에요|ko
뽀로로|Pororo the Little Penguin|뽀로로|easy|파란 펭귄 캐릭터예요|ko
크롱|Crong|크롱|medium|뽀로로의 초록 공룡 친구예요|ko
탄지로|Tanjiro Kamado|탄지로|easy|귀멸의 칼날 주인공이에요
네즈코|Nezuko Kamado|네즈코|easy|귀멸의 칼날의 여동생이에요
고죠|Satoru Gojo|고죠|medium|주술회전의 강력한 선생님이에요
아니야|Anya Forger|아니야|easy|스파이 패밀리의 어린이 캐릭터예요
링크|Link|link zelda|easy|젤다의 전설 용사예요
젤다|Zelda|zelda|easy|젤다의 전설 공주예요
소닉|Sonic the Hedgehog|sonic|easy|빠른 파란 고슴도치예요
루이지|Luigi|luigi|easy|마리오의 동생이에요
배지터|Vegeta|vegeta|easy|드래곤볼의 사이어인 왕자예요
조로|Roronoa Zoro|zoro|easy|원피스의 삼도류 검사예요
사스케|Sasuke Uchiha|sasuke|easy|나루토의 친구·라이벌이에요
카카시|Kakashi Hatake|kakashi|easy|나루토의 선생님이에요
헐크|Hulk|hulk|easy|화가 나면 커지는 마블 히어로예요
토르|Thor|thor|easy|천둥의 마블 히어로예요
타노스|Thanos|thanos|easy|핑거스냅의 마블 빌런이에요
조커|Joker (character)|joker|easy|배트맨의 대표 빌런이에요
원더우먼|Wonder Woman|wonder woman|easy|DC의 여전사 히어로예요
캡틴아메리카|Captain America|captain america|easy|방패의 마블 히어로예요
블랙팬서|Black Panther (character)|black panther|medium|와칸다의 마블 히어로예요
닥터스트레인지|Doctor Strange|doctor strange|medium|마법 망토의 마블 히어로예요
앤트맨|Ant-Man|ant-man|medium|작아질 수 있는 마블 히어로예요
로키|Loki|loki|medium|장난과 마법의 마블 캐릭터예요
유재석|유재석|yoo jae-suk|easy|국민 MC예요|ko
강호동|강호동|kang ho-dong|easy|힘센 예능 MC예요|ko
김종국|김종국|kim jong-kook|easy|런닝맨의 짐종국이에요|ko
이광수|이광수|lee kwang-soo|easy|런닝맨의 기린 예능인예요|ko
송지효|송지효|song ji-hyo|easy|런닝맨 멤버 배우예요|ko
수지|Suzy|배수지|easy|원더걸스 출신 배우·가수예요|ko
한소희|Han So-hee|한소희|medium|드라마 배우예요|ko
"""

TECH = r"""
일론머스크|Elon Musk|elon musk,머스크|easy|테슬라·스페이스X CEO예요
스티브잡스|Steve Jobs|steve jobs,잡스|easy|애플 창업자예요
빌게이츠|Bill Gates|bill gates|easy|마이크로소프트 창업자예요
마크저커버그|Mark Zuckerberg|zuckerberg|easy|페이스북(메타) 창업자예요
제프베이조스|Jeff Bezos|bezos|easy|아마존 창업자예요
젠슨황|Jensen Huang|jensen huang|easy|엔비디아 CEO예요
팀쿡|Tim Cook|tim cook|easy|애플 현재 CEO예요
사티아|Satya Nadella|nadella|medium|마이크로소프트 CEO예요
래리페이지|Larry Page|larry page|hard|구글 공동창업자예요
세르게이브린|Sergey Brin|sergey brin|hard|구글 공동창업자예요
샘알트먼|Sam Altman|sam altman|easy|오픈AI CEO예요
순다르|Sundar Pichai|sundar pichai|medium|구글·알파벳 CEO예요
잭도시|Jack Dorsey|jack dorsey|hard|트위터 공동창업자예요
브라이언체스키|Brian Chesky|brian chesky|hard|에어비앤비 창업자예요
트래비스|Travis Kalanick|kalanick|hard|우버 공동창업자예요
리드헤이스팅스|Reed Hastings|reed hastings|hard|넷플릭스 공동창업자예요
다니엘엑|Daniel Ek|daniel ek|hard|스포티파이 창업자예요
마윈|Jack Ma|jack ma,마윈|easy|알리바바 창업자예요
마화텅|Pony Ma|ma huateng|hard|텐센트 창업자예요
이재용|이재용|lee jae-yong|easy|삼성전자 회장이에요|ko
방시혁|Bang Si-hyuk|방시혁|medium|하이브 의장·BTS 프로듀서예요|ko
박진영|Park Jin-young|jyp|easy|JYP 엔터 수장이에요|ko
이수만|Lee Soo-man|이수만|medium|SM 창립자예요|ko
양현석|Yang Hyun-suk|양현석|medium|YG 창립자예요|ko
김범수카카오|Kim Beom-su|김범수|medium|카카오 창업자예요|ko
이해진|Lee Hae-jin|이해진|hard|네이버 창업자예요|ko
정몽구|Chung Mong-koo|정몽구|hard|현대차 그룹 인물이에요|ko
정의선|Chung Eui-sun|정의선|medium|현대차 그룹 회장이에요|ko
최태원|Chey Tae-won|최태원|hard|SK 회장이에요|ko
구광모|Koo Kwang-mo|구광모|hard|LG 회장이에요|ko
워런버핏|Warren Buffett|buffett|easy|투자의 귀재예요
찰스멍거|Charlie Munger|munger|hard|버핏의 파트너 투자자예요
레이달리오|Ray Dalio|ray dalio|hard|세계적 투자자예요
피터틸|Peter Thiel|peter thiel|hard|페이팔 마피아 투자자예요
마크앤드리슨|Marc Andreessen|andreessen|hard|유명 벤처 투자자예요
비탈릭|Vitalik Buterin|vitalik|medium|이더리움 창시자예요
사토시|Satoshi Nakamoto|satoshi|hard|비트코인을 만든 익명 인물이에요
데미스|Demis Hassabis|demis hassabis|medium|딥마인드 CEO·AI 연구자예요
일리야|Ilya Sutskever|ilya|hard|유명 AI 연구자예요
얀르쿤|Yann LeCun|lecun|hard|딥러닝 거장 연구자예요
제프리힌튼|Geoffrey Hinton|hinton|hard|AI 대부로 불리는 연구자예요
앤드류응|Andrew Ng|andrew ng|medium|AI·온라인 교육으로 유명한 교수예요
피차이2|Sundar Pichai|pichai|medium|구글을 이끄는 CEO예요
나델라2|Satya Nadella|satya|medium|MS를 이끄는 CEO예요
리사수|Lisa Su|lisa su|medium|AMD CEO예요
팻겔싱어|Pat Gelsinger|gelsinger|hard|인텔 CEO였어요
조비든아님|Tim Berners-Lee|berners-lee|hard|월드와이드웹을 만든 사람이에요
가브리엘|Gabriel|x|hard|skip
스티브워즈니악|Steve Wozniak|wozniak|medium|애플 공동창업자예요
폴앨런|Paul Allen|paul allen|hard|마이크로소프트 공동창업자예요
마이클델|Michael Dell|michael dell|hard|델 컴퓨터 창업자예요
하워드슐츠|Howard Schultz|schultz|hard|스타벅스를 키운 경영자예요
리차드브랜슨|Richard Branson|branson|medium|버진 그룹 창업자예요
오프라|Oprah Winfrey|oprah|easy|토크쇼 여왕·미디어 사업가예요
일론2|Elon Musk|elon|easy|전기차와 로켓 기업을 이끌어요
잡스2|Steve Jobs|jobs|easy|아이폰을 세상에 내놓은 창업자예요
게이츠2|Bill Gates|gates|easy|윈도우로 유명한 창업자예요
머스크테슬라|Elon Musk|tesla ceo|easy|테슬라를 이끄는 사업가예요
주커버그2|Mark Zuckerberg|zuck|easy|소셜미디어 제국을 만든 창업자예요
베이조스2|Jeff Bezos|amazon|easy|온라인 쇼핑 제국을 만든 창업자예요
황젠슨2|Jensen Huang|nvidia|easy|AI 칩 기업 엔비디아 CEO예요
알트먼2|Sam Altman|openai|easy|챗GPT의 오픈AI를 이끌어요
쿡2|Tim Cook|apple ceo|easy|애플을 운영하는 CEO예요
"""


def http_json(url: str, retries: int = 5):
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=18) as res:
                return json.load(res)
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (429, 503):
                time.sleep(1.5 * (i + 1))
                continue
            if e.code == 404:
                return None
            time.sleep(0.5 * (i + 1))
        except Exception as e:
            last = e
            time.sleep(0.6 * (i + 1))
    return None


def _tokens(s: str) -> set[str]:
    s = (s or "").lower()
    parts = re.split(r"[^0-9a-zA-Z가-힣]+", s)
    return {p for p in parts if len(p) >= 2}


def page_matches_seed(data: dict, row: dict) -> bool:
    """Reject clearly wrong Wikipedia pages (wrong person/thing)."""
    title = data.get("title") or ""
    desc = data.get("description") or ""
    extract = data.get("extract") or ""
    blob = f"{title} {desc} {extract}".lower()
    seeds = _tokens(row["wiki"]) | _tokens(row["name"])
    for a in row.get("aliases") or []:
        seeds |= _tokens(a)
    # latin/hangul meaningful tokens only
    seeds = {t for t in seeds if not t.isdigit()}
    if not seeds:
        return True
    # strong: wiki title exact-ish
    wiki_l = row["wiki"].lower().strip()
    if wiki_l and wiki_l in title.lower():
        return True
    if any(t in blob for t in seeds if len(t) >= 3):
        return True
    # hangul short names (2 chars)
    if any(t in blob for t in seeds if re.search(r"[가-힣]", t)):
        return True
    return False


def resolve_page(lang: str, title: str, row: dict | None = None):
    url = f"https://{lang}.wikipedia.org/api/rest_v1/page/summary/{urllib.parse.quote(title)}"
    data = http_json(url)
    if not data or data.get("type") == "disambiguation":
        return None
    thumb = (data.get("thumbnail") or {}).get("source") or (data.get("originalimage") or {}).get("source") or ""
    if not thumb:
        return None
    if row is not None and not page_matches_seed(data, row):
        return None
    return {"title": data.get("title") or title, "thumb": thumb, "lang": lang}


def search_title(lang: str, query: str):
    api = (
        f"https://{lang}.wikipedia.org/w/api.php"
        f"?action=opensearch&search={urllib.parse.quote(query)}&limit=5&namespace=0&format=json"
    )
    data = http_json(api)
    if isinstance(data, list) and len(data) > 1:
        return data[1]
    return []


def make_hint(seed: str, cat: str) -> str:
    base = seed.strip().rstrip(".! ")
    if not base.endswith(("요", "다", "죠")):
        base += "예요"
    base = base.replace("예요예요", "예요").replace("요예요", "요")
    if cat == "music" and any(k in base for k in ["그룹", "밴드"]):
        closing = "이 팀(그룹)의 이름은 무엇일까요?"
    elif cat == "film" and any(k in base for k in ["캐릭터", "포켓몬", "히어로", "주인공", "게임"]):
        closing = "이 캐릭터(또는 작품)의 이름은 무엇일까요?"
    else:
        closing = "이 사람의 이름은 무엇일까요?"
    return f"{base}. {closing}"


def process_one(row: dict):
    name = row["name"]
    if name.endswith("2") or "skip" in row["hint"] or row["hint"] == "skip":
        # allow intentional alias variants only if wiki resolves uniquely; drop pure dups later
        pass
    if "skip" in row["hint"]:
        return None

    order = [(row["wikiLang"], row["wiki"]), ("en", row["wiki"]), ("ko", name)]
    for a in row["aliases"][:4]:
        if re.search(r"[A-Za-z]", a):
            order.append(("en", a))
        if re.search(r"[가-힣]", a):
            order.append(("ko", a))
    for t in search_title(row["wikiLang"], row["wiki"])[:3]:
        order.append((row["wikiLang"], t))
    for t in search_title("en", row["aliases"][0] if row["aliases"] else name)[:3]:
        order.append(("en", t))

    seen = set()
    hit = None
    for lang, title in order:
        key = f"{lang}:{title.lower()}"
        if key in seen:
            continue
        seen.add(key)
        hit = resolve_page(lang, title, row)
        if hit:
            break
        time.sleep(0.05)

    if not hit:
        return None

    image = f"https://wsrv.nl/?url={urllib.parse.quote(hit['thumb'], safe='')}&w=900&h=560&fit=cover&output=jpg"
    return {
        "name": re.sub(r"\d+$", "", name).strip() if name[-1:].isdigit() and name not in {"BTS"} else name,
        "aliases": row["aliases"][:8],
        "hint": make_hint(row["hint"], row["category"]),
        "difficulty": row["difficulty"],
        "category": row["category"],
        "wiki": hit["title"],
        "wikiLang": hit["lang"],
        "image": image,
    }


def build_seeds():
    # fix G)I-dle typo in MUSIC
    music = MUSIC.replace("G)I-dle", "(G)I-dle")
    seeds = []
    seeds += parse_block("youtuber", YOUTUBER)
    seeds += parse_block("sports", SPORTS)
    seeds += parse_block("music", music)
    seeds += parse_block("history", HISTORY)
    seeds += parse_block("film", FILM)
    seeds += parse_block("tech", TECH)
    try:
        from extra_celebrity_seeds import ALL as EXTRA
        seeds += EXTRA
    except Exception as e:
        print("extra import warn", e)
    # drop obvious junk / non-person noise
    cleaned = []
    junk = {
        "가브리엘", "조비든아님", "이정모아님", "어피치아님", "제이미올리버아님",
        "미야", "파이브나이츠", "어몽어스", "폴가이즈", "브롤스타즈", "클래시로얄",
        "클래시오브클랜", "쿠키런", "메이플스토리", "로스트아크", "리그오브레전드",
        "발로란트", "오버워치", "배틀그라운드", "제페토", "로블록스스튜디오",
        "유튜브", "트위치", "틱톡", "인스타그램", "디스코드",
    }
    for s in seeds:
        if "skip" in s["hint"] or s["name"] in junk or "아님" in s["name"]:
            continue
        cleaned.append(s)
    # dedupe by name keeping first
    seen = set()
    uniq = []
    for s in cleaned:
        n = re.sub(r"\d+$", "", s["name"]).strip()
        s["name"] = n
        if n in seen:
            continue
        seen.add(n)
        uniq.append(s)
    return uniq


def main():
    seeds = build_seeds()
    print("seeds", len(seeds), Counter(s["category"] for s in seeds))

    results = []
    fails = []
    with ThreadPoolExecutor(max_workers=3) as ex:
        futs = {ex.submit(process_one, row): row["name"] for row in seeds}
        for i, fut in enumerate(as_completed(futs), 1):
            name = futs[fut]
            try:
                item = fut.result()
            except Exception as e:
                item = None
                print("err", name, e)
            if item:
                results.append(item)
            else:
                fails.append(name)
            if i % 40 == 0:
                print(f"progress {i}/{len(seeds)} ok={len(results)} fail={len(fails)}")
            time.sleep(0.03)

    # stable-ish: by category then name
    cat_order = {"youtuber": 0, "sports": 1, "music": 2, "history": 3, "film": 4, "tech": 5}
    targets = {"youtuber": 150, "sports": 200, "music": 200, "history": 150, "film": 150, "tech": 150}
    diff_rank = {"easy": 0, "medium": 1, "hard": 2}
    results.sort(key=lambda x: (cat_order.get(x["category"], 9), x["name"]))
    seen = set()
    uniq = []
    for it in results:
        if it["name"] in seen:
            continue
        seen.add(it["name"])
        uniq.append(it)

    # trim each category toward recommended mix (prefer easy then medium)
    trimmed = []
    by_cat = {}
    for it in uniq:
        by_cat.setdefault(it["category"], []).append(it)
    for cat, lim in targets.items():
        items = by_cat.get(cat, [])
        items.sort(key=lambda x: (diff_rank.get(x["difficulty"], 9), x["name"]))
        trimmed.extend(items[:lim])
    # keep overflow only if under global 1000 and some cats short
    short = {c: targets[c] - len([x for x in trimmed if x["category"] == c]) for c in targets}
    if sum(short.values()) > 0:
        for cat, need in short.items():
            if need <= 0:
                continue
            have = {x["name"] for x in trimmed if x["category"] == cat}
            extra = [x for x in by_cat.get(cat, []) if x["name"] not in have]
            trimmed.extend(extra[:need])
    uniq = trimmed
    uniq.sort(key=lambda x: (cat_order.get(x["category"], 9), x["name"]))

    OUT.write_text(
        "/**\n"
        f" * 유명인 타자 DB — {len(uniq)}명 (추천 비중 · 위키 사진 전수검증)\n"
        " * 생성: scripts/build_1000_celebrities.py\n"
        " */\n"
        "(function () {\n"
        "  window.SB_DATA = window.SB_DATA || {};\n"
        f"  window.SB_DATA.celebrities = {json.dumps(uniq, ensure_ascii=False, separators=(',', ':'))};\n"
        "})();\n",
        encoding="utf-8",
    )
    c = Counter(x["category"] for x in uniq)
    print(f"wrote {OUT} total={len(uniq)}")
    print("mix", dict(c))
    print("fails", len(fails), fails[:30])


if __name__ == "__main__":
    main()
