# -*- coding: utf-8 -*-
"""
전수 검사: 위키피디아 제목·썸네일·요약이 확인된 유명인만 DB에 남김.
이름/별칭/힌트/wiki/image 를 일관되게 맞춤.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "js" / "celebrities.js"
UA = {
    "User-Agent": "gaming_SB/1.0 (https://indadady.github.io/gaming_SB/; tourmaker.kr)",
    "Accept": "application/json",
}

# (한글이름, aliases, wiki_lang, wiki_title, difficulty, hint_seed)
# wiki_title 이 비면 이름/별칭으로 자동 탐색
SEED: list[tuple] = []


def add(name, aliases, wiki, diff, hint, lang="ko"):
    SEED.append((name, aliases, lang, wiki, diff, hint))


# ========== 한국 스포츠 ==========
add("손흥민", ["son heung-min", "son heungmin", "흥민", "쏘니"], "손흥민", "easy",
    "영국 토트넘에서 뛰는 대한민국 축구 국가대표 공격수예요. 빠른 스피드와 골 결정력으로 유명하고 별명은 쏘니예요.")
add("이강인", ["lee kangin", "강인"], "이강인", "easy",
    "파리 생제르맹 등 유럽 빅클럽에서 뛴 한국 축구 미드필더예요. 어린 나이에 세계적으로 주목받았어요.")
add("김민재", ["kim min-jae", "김민재 축구", "민재"], "김민재 (축구 선수)", "easy",
    "바이에른 뮌헨에서 뛰는 한국 수비수예요. 튼튼한 수비로 ‘몬스터 디펜더’로도 불려요.")
add("황희찬", ["hwang hee-chan", "희찬"], "황희찬", "easy",
    "잉글랜드 울버햄튼에서 뛰는 한국 공격수예요. 결정적인 골을 잘 넣는 선수로 유명해요.")
add("박지성", ["park ji-sung", "두 개의 심장"], "박지성", "easy",
    "맨체스터 유나이티드에서 활약한 한국 축구 레전드예요. ‘두 개의 심장’이라는 별명이 있었어요.")
add("차범근", ["cha bum-kun", "차붐"], "차범근", "medium",
    "분데스리가에서 이름을 떨친 한국 축구 전설이에요. 별명은 차붐이에요.")
add("김연아", ["yuna kim", "연아"], "김연아", "easy",
    "피겨스케이팅 올림픽 금메달리스트예요. 우아한 연기로 ‘피겨 여왕’으로 불려요.")
add("김연경", ["kim yeon-koung", "연경"], "김연경", "easy",
    "대한민국을 대표하는 배구 선수예요. 강력한 스파이크로 ‘배구 여제’로 불려요.")
add("류현진", ["hyun-jin ryu", "몬스터"], "류현진", "medium",
    "MLB에서도 활약한 한국 왼손 투수예요. ‘몬스터’라는 별명이 있어요.")
add("이승엽", ["lee seung-yuop", "국민타자"], "이승엽", "easy",
    "한국 야구의 홈런왕으로 유명한 타자예요. ‘국민타자’로 불려요.")
add("오타니 쇼헤이", ["shohei ohtani", "오타니", "쇼헤이 오타니"], "오타니 쇼헤이", "easy",
    "투수도 하고 타자도 하는 야구 슈퍼스타예요. 일본 출신으로 MLB에서 대기록을 세웠어요.", "ko")
add("이세돌", ["lee sedol"], "이세돌", "easy",
    "인공지능 알파고와 대국한 것으로 유명한 바둑 기사예요.")
add("신진서", ["shin jin-seo"], "신진서", "medium",
    "세계 바둑 순위에서 최정상급으로 평가받는 한국 기사예요.")
add("박태환", ["park tae-hwan"], "박태환", "medium",
    "수영 올림픽 금메달리스트예요. 자유형으로 유명해요.")
add("안산", ["an san"], "안산 (양궁 선수)", "medium",
    "양궁 올림픽에서 여러 금메달을 딴 한국 선수예요.")

# ========== K-pop / 예능 ==========
add("BTS", ["방탄소년단", "bts", "bangtan"], "방탄소년단", "easy",
    "전 세계를 휩쓴 대한민국 7인조 보이그룹이에요. Dynamite, Butter 같은 히트곡과 ARMY 팬덤으로 유명해요.")
add("RM", ["김남준", "rap monster", "남준"], "RM", "easy",
    "BTS의 리더이자 래퍼예요. 본명은 김남준이고 영어와 독서에도 능해요.")
add("진", ["김석진", "jin", "석진"], "진 (가수)", "easy",
    "BTS의 비주얼 멤버예요. The Astronaut 같은 솔로곡이 있고 본명은 김석진이에요.")
add("슈가", ["민윤기", "suga", "agust d", "윤기"], "슈가 (래퍼)", "medium",
    "BTS의 래퍼 멤버예요. Agust D라는 이름으로도 활동하고 본명은 민윤기예요.")
add("제이홉", ["j-hope", "정호석", "jhope"], "제이홉", "easy",
    "BTS의 메인댄서예요. 밝은 에너지와 Hope World로 유명하고 본명은 정호석이에요.")
add("지민", ["박지민", "jimin"], "지민 (1995년)", "easy",
    "BTS의 메인댄서·보컬 멤버예요. Like Crazy 솔로로도 유명하고 본명은 박지민이에요.")
add("뷔", ["김태형", "v", "태형"], "뷔", "easy",
    "BTS 멤버로 독특한 보이스가 돋보여요. 겨울곰으로도 불리고 본명은 김태형이에요.")
add("정국", ["전정국", "jungkook"], "정국", "easy",
    "BTS의 막내 멤버예요. Golden 같은 솔로 히트곡이 많은 만능 보컬·댄서예요.")
add("블랙핑크", ["blackpink", "블핑"], "블랙핑크", "easy",
    "YG 소속 4인조 걸그룹이에요. How You Like That, Pink Venom 같은 강렬한 무대로 유명해요.")
add("제니", ["jennie", "김제니"], "제니 (가수)", "easy",
    "블랙핑크 멤버이자 솔로 가수예요. Solo, You & Me 같은 곡으로 유명해요.")
add("리사", ["lalisa", "lisa", "라리사"], "리사 (래퍼)", "easy",
    "블랙핑크의 메인댄서예요. 태국 출신으로 춤 실력이 세계적으로 유명해요.")
add("로제", ["rosé", "rose", "박채영"], "로제 (가수)", "easy",
    "블랙핑크의 메인보컬이에요. APT. 같은 솔로곡으로도 크게 히트했어요.")
add("지수", ["jisoo", "김지수"], "지수 (가수)", "easy",
    "블랙핑크 멤버이자 배우로도 활동해요. 우아한 비주얼로 유명해요.")
add("아이유", ["iu", "이지은"], "아이유", "easy",
    "가수이자 배우로도 활동하는 대한민국 디바예요. 밤편지, 좋은 날 같은 명곡이 있어요.")
add("뉴진스", ["newjeans", "뉴진쓰"], "뉴진스", "easy",
    "하이브(어도어) 소속 5인조 걸그룹이에요. Attention, Ditto로 큰 인기를 얻었어요.")
add("민지", ["minji", "김민지"], "민지 (뉴진스)", "easy",
    "뉴진스의 멤버예요. 리더급 비주얼로 유명해요.")
add("하니", ["hanni", "팜응옥한"], "하니 (뉴진스)", "easy",
    "뉴진스 멤버예요. 베트남계로 사랑스러운 매력이 돋보여요.")
add("다니엘", ["danielle", "모지혜"], "다니엘 (뉴진스)", "easy",
    "뉴진스 멤버예요. 호주 출신으로 보컬이 뛰어나요.")
add("해린", ["haerin", "강해린"], "해린", "easy",
    "뉴진스 멤버예요. 고양이 같은 비주얼로 유명해요.")
add("혜인", ["hyein", "이혜인"], "혜인", "medium",
    "뉴진스의 막내 멤버예요.")
add("에스파", ["aespa"], "에스파", "easy",
    "SM 소속 걸그룹이에요. 현실 멤버와 아바타가 함께하는 콘셉트로 유명해요.")
add("카리나", ["karina", "유지민"], "카리나 (가수)", "easy",
    "에스파의 리더예요. 카리스마 있는 무대와 비주얼로 유명해요.")
add("윈터", ["winter", "김민정"], "윈터 (가수)", "easy",
    "에스파 멤버예요. 청량한 비주얼과 보컬로 인기가 많아요.")
add("지젤", ["giselle"], "지젤 (가수)", "medium",
    "에스파의 래퍼 멤버예요.")
add("닝닝", ["ningning"], "닝닝", "medium",
    "에스파 멤버예요. 중국 출신 보컬로 유명해요.")
add("아이브", ["ive"], "Ive (group)", "easy",
    "스타쉽 소속 걸그룹이에요. 장원영, 안유진 등이 활동해요.", "en")
add("장원영", ["jang wonyoung", "원영"], "장원영", "easy",
    "아이브의 센터예요. ‘비주얼 여신’으로 불릴 만큼 화제가 많아요.")
add("안유진", ["ahn yujin", "유진"], "안유진", "easy",
    "아이브의 리더예요. 카리스마와 실력으로 사랑받아요.")
add("르세라핌", ["le sserafim"], "Le Sserafim", "easy",
    "하이브 소속 걸그룹이에요. Fearless 같은 곡으로 유명해요.", "en")
add("트와이스", ["twice"], "Twice", "easy",
    "JYP 소속 걸그룹이에요. TT, Cheer Up 같은 중독성 있는 노래로 유명해요.", "en")
add("나연", ["nayeon", "임나연"], "나연", "easy",
    "트와이스 멤버예요. 밝은 에너지와 보컬로 인기가 많아요.")
add("지효", ["jihyo", "박지효"], "지효", "easy",
    "트와이스의 리더이자 메인보컬이에요.")
add("사나", ["sana", "미나토자키 사나"], "사나", "easy",
    "트와이스 멤버예요. 일본 출신으로 ‘샤샤샤’로도 유명해요.")
add("모모", ["momo", "히라이 모모"], "모모 (가수)", "easy",
    "트와이스의 메인댄서예요. 일본 출신이에요.")
add("쯔위", ["tzuyu", "저우쯔위"], "쯔위", "easy",
    "트와이스 막내예요. 대만 출신으로 비주얼이 뛰어나요.")
add("세븐틴", ["seventeen", "svt"], "Seventeen (South Korean band)", "easy",
    "13인조 보이그룹이에요. 자체 제작 무대로 유명하고 SVT라고도 불러요.", "en")
add("스트레이 키즈", ["stray kids", "스키즈"], "Stray Kids", "easy",
    "JYP 소속 보이그룹이에요. 자체 작사·작곡으로 강렬한 무대를 선보여요.", "en")
add("필릭스", ["felix", "필릭스 스트레이키즈"], "Felix (rapper)", "easy",
    "스트레이 키즈 멤버예요. 낮고 매력적인 목소리로 유명해요.", "en")
add("아이들", ["gidle", "(여자)아이들"], "(G)I-dle", "easy",
    "큐브 소속 걸그룹이에요. 톰보이 같은 곡과 자체 프로듀싱으로 유명해요.", "en")
add("소연", ["soyeon", "전소연"], "전소연", "easy",
    "(여자)아이들의 리더이자 프로듀서예요.")
add("레드벨벳", ["red velvet"], "Red Velvet (group)", "easy",
    "SM 소속 걸그룹이에요. 빨간 맛, Psycho 같은 곡으로 유명해요.", "en")
add("아이린", ["irene", "배주현"], "아이린", "easy",
    "레드벨벳의 리더예요. 우아한 비주얼로 유명해요.")
add("웬디", ["wendy", "손승완"], "웬디 (가수)", "easy",
    "레드벨벳의 메인보컬이에요.")
add("엑소", ["exo"], "Exo", "easy",
    "SM 소속 보이그룹이에요. 늑대와 미인 같은 곡으로 유명해요.", "en")
add("백현", ["baekhyun", "변백현"], "백현", "easy",
    "엑소 멤버이자 솔로 가수로도 활약해요.")
add("디오", ["d.o.", "도경수"], "디오 (가수)", "easy",
    "엑소 멤버이자 배우로도 유명해요. 본명은 도경수예요.")
add("싸이", ["psy", "박재상"], "싸이", "easy",
    "강남스타일로 전 세계 말춤 열풍을 일으킨 가수예요.")
add("지드래곤", ["g-dragon", "gd", "권지용"], "지드래곤", "easy",
    "빅뱅의 리더이자 패션 아이콘인 가수예요. 본명은 권지용이에요.")
add("임영웅", ["lim young-woong", "영웅"], "임영웅", "easy",
    "트로트 오디션으로 스타가 된 가수예요. 따뜻한 목소리로 세대를 아우르며 사랑받아요.")
add("유재석", ["yoo jae-suk", "메뚜기"], "유재석", "easy",
    "대한민국 국민 MC예요. 런닝맨, 무한도전 등 예능의 중심이에요.")
add("강호동", ["kang ho-dong"], "강호동", "easy",
    "힘이 넘치고 유쾌한 예능 MC예요. 1박 2일 등으로 유명해요.")
add("김종국", ["kim jong-kook", "짐종국"], "김종국", "easy",
    "런닝맨 멤버이자 가수예요. 운동을 열심히 해서 ‘짐종국’으로도 불려요.")
add("이광수", ["lee kwang-soo"], "이광수", "easy",
    "런닝맨에 나왔던 배우·예능인예요. 기린처럼 키가 커서 화제가 됐어요.")
add("송지효", ["song ji-hyo"], "송지효", "easy",
    "런닝맨 멤버이자 배우예요.")
add("마동석", ["don lee", "돈 리"], "마동석", "easy",
    "범죄도시 시리즈의 마석도 형사로 유명한 배우예요. 우락부락한 체격이 트레이드마크예요.")
add("공유", ["gong yoo"], "공유", "easy",
    "도깨비, 오징어 게임 등으로 유명한 한국 배우예요.")
add("이정재", ["lee jung-jae"], "이정재", "easy",
    "오징어 게임에서 성기훈 역할을 맡아 세계적으로 유명해진 배우예요.")
add("정호연", ["jung ho-yeon"], "정호연", "medium",
    "오징어 게임의 강새벽 역할로 세계적으로 이름을 알린 배우·모델이에요.")
add("박서준", ["park seo-joon"], "박서준", "easy",
    "이태원 클라쓰 등으로 유명한 한국 배우예요.")
add("박보검", ["park bo-gum"], "박보검", "easy",
    "응답하라 1988 등으로 사랑받은 배우예요.")
add("송중기", ["song joong-ki"], "송중기", "easy",
    "태양의 후예, 빈센조 등으로 유명한 배우예요.")
add("현빈", ["hyun bin"], "현빈", "easy",
    "사랑의 불시착으로 유명한 배우예요.")
add("손예진", ["son ye-jin"], "손예진", "easy",
    "사랑의 불시착으로 유명한 배우예요.")
add("김수현", ["kim soo-hyun"], "김수현", "easy",
    "나의 아저씨 등 드라마로 유명한 배우예요.")
add("수지", ["suzy", "배수지"], "배수지", "easy",
    "원더걸스 출신 가수이자 배우예요.")
add("송혜교", ["song hye-kyo"], "송혜교", "easy",
    "태양의 후예 등으로 유명한 배우예요.")
add("이병헌", ["lee byung-hun"], "이병헌", "easy",
    "한국을 대표하는 배우예요. 오징어 게임 프론트맨으로도 나왔어요.")
add("송강호", ["song kang-ho"], "송강호", "medium",
    "기생충 등으로 세계적으로 인정받은 배우예요.")
add("봉준호", ["bong joon-ho"], "봉준호", "easy",
    "영화 기생충으로 오스카를 받은 한국 감독이에요.")
add("박찬욱", ["park chan-wook"], "박찬욱", "medium",
    "올드보이 등으로 유명한 한국 영화감독이에요.")
add("황동혁", ["hwang dong-hyuk"], "황동혁", "easy",
    "오징어 게임의 감독이에요.")
add("페이커", ["faker", "이상혁", "lee sang-hyeok"], "페이커", "easy",
    "리그 오브 레전드 프로게이머예요. T1 미드로 월드 챔피언을 여러 번 차지했어요.")
add("박진영", ["park jin-young", "jyp"], "박진영", "easy",
    "JYP 엔터테인먼트를 이끄는 가수·프로듀서예요.")
add("방시혁", ["bang si-hyuk"], "방시혁", "medium",
    "하이브를 이끈 음악 프로듀서예요. BTS를 세계적 스타로 키운 인물이에요.")

# ========== 세계 축구 ==========
add("메시", ["리오넬 메시", "lionel messi", "messi", "leo messi"], "리오넬 메시", "easy",
    "아르헨티나 출신 축구 선수예요. 환상적인 드리블로 GOAT 후보로 불리고 월드컵도 우승했어요.")
add("호날두", ["크리스티아누 호날두", "cristiano ronaldo", "ronaldo", "cr7"], "크리스티아누 호날두", "easy",
    "포르투갈 출신 축구 스타예요. 골을 넣고 SIUUU 세레머니를 하는 것으로 유명해요.")
add("음바페", ["킬리안 음바페", "kylian mbappé", "mbappe"], "킬리안 음바페", "easy",
    "프랑스 출신 축구 슈퍼스타예요. 엄청난 스피드 돌파로 유명해요.")
add("홀란", ["엘링 홀란", "erling haaland", "haaland", "홀란드"], "엘링 홀란", "easy",
    "노르웨이 출신 맨체스터 시티 공격수예요. 키가 크고 골을 많이 넣어요.")
add("네이마르", ["neymar", "네이마르 주니어"], "네이마르", "easy",
    "브라질 출신 드리블 마법사 축구선수예요.")
add("살라", ["모하메드 살라", "mohamed salah", "salah", "살라흐"], "모하메드 살라", "easy",
    "이집트 출신으로 리버풀에서 뛰는 윙어예요.")
add("케인", ["해리 케인", "harry kane"], "해리 케인", "easy",
    "잉글랜드 국가대표 스트라이커예요. 바이에른 뮌헨에서도 활약해요.")
add("벨링엄", ["주드 벨링엄", "jude bellingham"], "주드 벨링엄", "easy",
    "잉글랜드 출신으로 레알 마드리드에서 뛰는 미드필더예요.")
add("비니시우스 주니어", ["vinicius junior", "vinicius", "비니"], "비니시우스 주니어", "easy",
    "브라질 출신 레알 마드리드 윙어예요.")
add("야말", ["라미 야말", "lamine yamal"], "라미네 야말", "easy",
    "바르셀로나의 초신성 윙어예요. 아주 어린 나이에 세계적으로 유명해졌어요.")
add("드브라위너", ["케빈 더브라위너", "kevin de bruyne", "de bruyne"], "케빈 더브라위너", "medium",
    "벨기에 출신 맨체스터 시티 플레이메이커예요.")
add("모드리치", ["루카 모드리치", "luka modrić", "modric"], "루카 모드리치", "medium",
    "크로아티아 출신 레알 마드리드 미드필더예요.")
add("펠레", ["pele"], "펠레", "easy",
    "브라질 축구의 황제로 불리는 전설적인 선수예요.")
add("마라도나", ["디에고 마라도나", "diego maradona"], "디에고 마라도나", "easy",
    "아르헨티나 축구의 전설이에요. ‘신의 손’ 에피소드로도 유명해요.")
add("지단", ["지네딘 지단", "zinedine zidane"], "지네딘 지단", "medium",
    "프랑스 축구 레전드이자 감독으로도 유명해요.")
add("로날디뉴", ["ronaldinho"], "호나우지뉴", "easy",
    "브라질 출신으로 마법 같은 드리블을 보여준 축구선수예요.")
add("베컴", ["데이비드 베컴", "david beckham"], "데이비드 베컴", "easy",
    "잉글랜드 축구 스타이자 패션 아이콘이에요.")
add("레반도프스키", ["로베르트 레반도프스키", "robert lewandowski"], "로베르트 레반도프스키", "medium",
    "폴란드 출신 스트라이커예요. 바르셀로나에서도 활약해요.")

# ========== NBA / 기타 스포츠 ==========
add("마이클 조던", ["michael jordan", "mj", "조던"], "마이클 조던", "easy",
    "시카고 불스의 NBA 전설이에요. 농구 황제로 불려요.", "ko")
add("르브론 제임스", ["lebron james", "르브론", "킹제임스"], "르브론 제임스", "easy",
    "NBA 슈퍼스타예요. ‘킹 제임스’로 불리며 만능 플레이를 해요.", "ko")
add("스테판 커리", ["stephen curry", "스테프 커리", "커리"], "스테픈 커리", "easy",
    "골든스테이트의 3점 슛 마법사예요.", "ko")
add("코비 브라이언트", ["kobe bryant", "코비", "블랙맘바"], "코비 브라이언트", "easy",
    "LA 레이커스의 전설이에요. 별명은 블랙맘바예요.", "ko")
add("케빈 듀란트", ["kevin durant", "kd"], "케빈 듀란트", "medium",
    "NBA 득점 머신으로 유명한 선수예요.", "ko")
add("야니스 아데토쿤보", ["giannis antetokounmpo", "야니스", "그리스 프릭"], "야니스 아데토쿤보", "medium",
    "밀워키 벅스의 NBA 스타예요. ‘그리스 프릭’으로 불려요.", "ko")
add("루카 돈치치", ["luka doncic", "돈치치"], "루카 돈치치", "medium",
    "슬로베니아 출신 NBA 슈퍼스타예요.", "ko")
add("니콜라 요키치", ["nikola jokić", "요키치"], "니콜라 요키치", "medium",
    "덴버 너기츠의 센터예요. MVP를 받은 패스 능력으로 유명해요.", "ko")
add("빅터 웸반야마", ["victor wembanyama", "웸반야마"], "빅터 웸반야마", "easy",
    "키가 매우 큰 NBA 초신성이에요. 샌안토니오 스퍼스 소속이에요.", "ko")
add("세레나 윌리엄스", ["serena williams"], "세레나 윌리엄스", "easy",
    "테니스 역사상 최고의 여선수 중 한 명이에요.", "ko")
add("로저 페더러", ["roger federer", "페더러"], "로저 페더러", "easy",
    "우아한 플레이로 사랑받은 테니스 황제예요. 스위스 출신이에요.", "ko")
add("라파엘 나달", ["rafael nadal", "나달"], "라파엘 나달", "easy",
    "클레이 코트에 강한 테니스 선수예요. 스페인 출신이에요.", "ko")
add("노박 조코비치", ["novak djokovic", "조코비치"], "노바크 조코비치", "easy",
    "테니스 그랜드슬램을 가장 많이 우승한 선수 중 한 명이에요.", "ko")
add("우사인 볼트", ["usain bolt", "볼트"], "우사인 볼트", "easy",
    "세계 최속 스프린터로 불리는 자메이카 육상 선수예요.", "ko")
add("마이클 펠프스", ["michael phelps", "펠프스"], "마이클 펠프스", "easy",
    "올림픽 금메달을 가장 많이 딴 수영 선수예요.", "ko")
add("타이거 우즈", ["tiger woods", "우즈"], "타이거 우즈", "easy",
    "골프계의 황제로 불리는 선수예요.", "ko")
add("시몬 바일스", ["simone biles", "바일스"], "시몬 바일스", "medium",
    "체조 여제로 불리는 미국 선수예요.", "ko")
add("막스 베르스타펜", ["max verstappen", "베르스타펜"], "막스 베르스타펜", "easy",
    "F1 월드챔피언 드라이버예요. 레드불 팀으로 유명해요.", "ko")
add("루이스 해밀턴", ["lewis hamilton", "해밀턴"], "루이스 해밀턴", "easy",
    "F1 역사상 손꼽히는 전설적인 드라이버예요.", "ko")
add("무하마드 알리", ["muhammad ali", "알리"], "무함마드 알리", "easy",
    "복싱 전설이에요. ‘나비처럼 날아 벌처럼 쏘라’는 말로도 유명해요.", "ko")
add("마이크 타이슨", ["mike tyson", "타이슨"], "마이크 타이슨", "easy",
    "헤비급 복싱의 무시무시한 펀치로 유명한 선수예요.", "ko")

# ========== 할리우드 / 음악 ==========
add("톰 크루즈", ["tom cruise"], "톰 크루즈", "easy",
    "미션 임파서블 시리즈로 유명한 배우예요. 직접 스턴트를 해요.", "ko")
add("레오나르도 디카프리오", ["leonardo dicaprio", "디카프리오", "레오"], "레오나르도 디카프리오", "easy",
    "타이타닉으로 유명하고 오스카도 받은 배우예요.", "ko")
add("로버트 다우니 주니어", ["robert downey jr", "rdj", "아이언맨 배우"], "로버트 다우니 주니어", "easy",
    "마블 영화에서 아이언맨을 연기한 배우예요.", "ko")
add("톰 홀랜드", ["tom holland"], "톰 홀랜드", "easy",
    "마블 영화에서 스파이더맨을 연기한 배우예요.", "ko")
add("젠데이아", ["zendaya"], "젠데이아", "easy",
    "스파이더맨 시리즈와 드라마로 유명한 배우·가수예요.", "ko")
add("마고 로비", ["margot robbie"], "마고 로비", "easy",
    "바비 영화로도 유명해진 할리우드 배우예요.", "ko")
add("라이언 레이놀즈", ["ryan reynolds", "데드풀 배우"], "라이언 레이놀즈", "easy",
    "데드풀을 연기한 배우예요. 유머 넘치는 대사로 유명해요.", "ko")
add("드웨인 존슨", ["dwayne johnson", "더 록", "록"], "드웨인 존슨", "easy",
    "레슬러 출신 액션 배우예요. 별명은 더 록이에요.", "ko")
add("윌 스미스", ["will smith"], "윌 스미스", "easy",
    "맨인블랙 등으로 유명한 배우이자 래퍼예요.", "ko")
add("조니 뎁", ["johnny depp"], "조니 뎁", "easy",
    "캐리비안의 해적에서 잭 스패로우를 연기한 배우예요.", "ko")
add("엠마 왓슨", ["emma watson"], "엠마 왓슨", "easy",
    "해리포터에서 헤르미온느를 연기한 배우예요.", "ko")
add("다니엘 래드클리프", ["daniel radcliffe"], "대니얼 래드클리프", "easy",
    "해리포터를 연기한 배우예요.", "ko")
add("크리스 에반스", ["chris evans", "캡틴 아메리카 배우"], "크리스 에반스", "easy",
    "마블에서 캡틴 아메리카를 연기한 배우예요.", "ko")
add("크리스 헴스워스", ["chris hemsworth"], "크리스 헴스워스", "easy",
    "마블에서 토르를 연기한 배우예요.", "ko")
add("스칼렛 요한슨", ["scarlett johansson"], "스칼렛 요한슨", "easy",
    "마블에서 블랙 위도우를 연기한 배우예요.", "ko")
add("키아누 리브스", ["keanu reeves"], "키아누 리브스", "easy",
    "매트릭스, 존 윅으로 유명한 배우예요.", "ko")
add("브래드 피트", ["brad pitt"], "브래드 피트", "easy",
    "할리우드를 대표하는 배우예요.", "ko")
add("안젤리나 졸리", ["angelina jolie", "졸리"], "앤젤리나 졸리", "easy",
    "툼레이더 등으로 유명한 배우예요.", "ko")
add("테일러 스위프트", ["taylor swift", "테일러"], "테일러 스위프트", "easy",
    "미국 팝 슈퍼스타예요. Eras Tour로 세계적인 공연을 했어요.", "ko")
add("마이클 잭슨", ["michael jackson", "mj"], "마이클 잭슨", "easy",
    "팝의 왕으로 불리는 전설적인 가수예요. 문워크 춤으로 유명해요.", "ko")
add("비틀즈", ["the beatles", "비틀스"], "비틀즈", "easy",
    "영국의 전설적인 록 밴드예요. Yesterday 같은 명곡이 많아요.", "ko")
add("비욘세", ["beyoncé", "beyonce"], "비욘세", "easy",
    "미국을 대표하는 팝·R&B 여왕이에요.", "ko")
add("아리아나 그란데", ["ariana grande"], "아리아나 그란데", "easy",
    "고음이 대단한 미국 팝 가수예요.", "ko")
add("저스틴 비버", ["justin bieber", "비버"], "저스틴 비버", "easy",
    "캐나다 출신으로 어린 나이에 세계적 스타가 된 팝 가수예요.", "ko")
add("에드시런", ["ed sheeran", "에드 시런"], "에드 시런", "easy",
    "기타를 치며 히트곡을 부르는 영국 가수예요.", "ko")
add("아델", ["adele"], "아델", "easy",
    "Hello 같은 감동 발라드로 유명한 영국 디바예요.", "ko")
add("빌리 아일리시", ["billie eilish", "빌리"], "빌리 아일리시", "easy",
    "독특한 음색의 미국 팝 스타예요.", "ko")
add("퀸", ["queen"], "퀸 (밴드)", "easy",
    "보헤미안 랩소디로 유명한 영국 록 밴드예요.", "ko")
add("프레디 머큐리", ["freddie mercury"], "프레디 머큐리", "easy",
    "록 밴드 퀸의 카리스마 보컬이에요.", "ko")
add("리한나", ["rihanna"], "리한나", "easy",
    "바베이도스 출신 팝 스타예요.", "ko")
add("브루노 마스", ["bruno mars"], "브루노 마스", "easy",
    "춤과 노래를 모두 잘하는 미국 팝 스타예요.", "ko")
add("레이디 가가", ["lady gaga", "가가"], "레이디 가가", "easy",
    "독특한 패션과 무대로 유명한 미국 팝 아티스트예요.", "ko")
add("듀아 리파", ["dua lipa"], "듀아 리파", "easy",
    "영국 출신 팝 스타예요.", "ko")
add("해리 스타일스", ["harry styles"], "해리 스타일스", "easy",
    "원디렉션 출신 솔로 가수예요.", "ko")
add("셀린 디온", ["celine dion"], "셀린 디옹", "easy",
    "타이타닉 OST로 유명한 가수예요.", "ko")

# ========== 과학/역사/예술 ==========
add("알베르트 아인슈타인", ["albert einstein", "아인슈타인"], "알베르트 아인슈타인", "easy",
    "상대성 이론으로 유명한 천재 물리학자예요.", "ko")
add("아이작 뉴턴", ["isaac newton", "뉴턴"], "아이작 뉴턴", "easy",
    "만유인력으로 유명한 과학자예요. 사과 이야기로도 잘 알려져 있어요.", "ko")
add("마리 퀴리", ["marie curie", "퀴리 부인"], "마리 퀴리", "easy",
    "방사능을 연구해 노벨상을 받은 과학자예요.", "ko")
add("스티븐 호킹", ["stephen hawking", "호킹"], "스티븐 호킹", "easy",
    "우주와 블랙홀을 연구한 물리학자예요.", "ko")
add("니콜라 테슬라", ["nikola tesla", "테슬라"], "니콜라 테슬라", "easy",
    "전기와 무선 기술의 선구자인 발명가예요.", "ko")
add("토마스 에디슨", ["thomas edison", "에디슨"], "토머스 에디슨", "easy",
    "전구를 실용화한 것으로 유명한 발명가예요.", "ko")
add("레오나르도 다빈치", ["leonardo da vinci", "다빈치"], "레오나르도 다빈치", "easy",
    "모나리자를 그린 르네상스 천재예요.", "ko")
add("빈센트 반 고흐", ["vincent van gogh", "고흐", "반 고흐"], "빈센트 반 고흐", "easy",
    "별이 빛나는 밤을 그린 화가예요.", "ko")
add("피카소", ["pablo picasso", "파블로 피카소"], "파블로 피카소", "easy",
    "현대미술을 이끈 거장 화가예요.", "ko")
add("스티브 잡스", ["steve jobs", "잡스"], "스티브 잡스", "easy",
    "애플을 창업한 사업가예요. 아이폰을 세상에 선보였어요.", "ko")
add("빌 게이츠", ["bill gates", "게이츠"], "빌 게이츠", "easy",
    "마이크로소프트를 창업한 사업가예요.", "ko")
add("일론 머스크", ["elon musk", "머스크"], "일론 머스크", "easy",
    "테슬라와 스페이스X를 이끄는 사업가예요.", "ko")
add("마크 저커버그", ["mark zuckerberg", "저커버그"], "마크 저커버그", "easy",
    "페이스북(메타)을 창업한 사업가예요.", "ko")
add("제프 베이조스", ["jeff bezos", "베이조스"], "제프 베이조스", "easy",
    "아마존을 창업한 사업가예요.", "ko")
add("세종대왕", ["세종", "이도"], "세종대왕", "easy",
    "훈민정음(한글)을 창제한 조선의 위대한 왕이에요.")
add("이순신", ["yi sun-sin", "충무공"], "이순신", "easy",
    "거북선과 한산도 대첩으로 나라를 지킨 조선 수군 명장이에요.")
add("유관순", ["yu gwan-sun"], "유관순", "easy",
    "3·1 운동 때 독립을 위해 싸운 독립운동가예요.")
add("안중근", ["ahn jung-geun"], "안중근", "easy",
    "하얼빈에서 민족을 위해 거사를 일으킨 독립운동가예요.")
add("윤동주", ["yun dong-ju"], "윤동주", "medium",
    "하늘과 바람과 별과 시로 유명한 시인예요.")
add("김구", ["kim gu", "백범"], "김구", "medium",
    "대한민국 임시정부를 이끈 독립운동가예요. 호는 백범이에요.")
add("마틴 루터 킹", ["martin luther king", "mlk"], "마틴 루터 킹 주니어", "easy",
    "미국에서 인종차별에 맞선 인권 운동가예요.", "ko")
add("넬슨 만델라", ["nelson mandela", "만델라"], "넬슨 만델라", "medium",
    "남아공의 인권 운동가이자 대통령이었어요.", "ko")
add("마하트마 간디", ["mahatma gandhi", "간디"], "마하트마 간디", "easy",
    "인도의 비폭력 독립운동가예요.", "ko")
add("나폴레옹", ["napoleon", "나폴레옹 보나파르트"], "나폴레옹 보나파르트", "easy",
    "프랑스의 황제이자 유명한 정복자예요.", "ko")
add("클레오파트라", ["cleopatra"], "클레오파트라", "easy",
    "고대 이집트의 지혜로운 여왕으로 유명해요.", "ko")
add("베토벤", ["beethoven", "루트비히 판 베토벤"], "루트비히 판 베토벤", "easy",
    "운명 교향곡으로 유명한 작곡가예요.", "ko")
add("모차르트", ["mozart", "볼프강 아마데우스 모차르트"], "볼프강 아마데우스 모차르트", "easy",
    "어린 시절부터 천재로 불린 클래식 작곡가예요.", "ko")
add("미야자키 하야오", ["hayao miyazaki", "하야오"], "미야자키 하야오", "easy",
    "센과 치히로, 토토로를 만든 지브리 거장 감독이에요.", "ko")
add("닐 암스트롱", ["neil armstrong", "암스트롱"], "닐 암스트롱", "easy",
    "달에 처음 발을 디딘 우주비행사예요.", "ko")
add("JK 롤링", ["j.k. rowling", "롤링"], "J. K. 롤링", "easy",
    "해리포터 시리즈를 쓴 영국 작가예요.", "ko")
add("셰익스피어", ["william shakespeare"], "윌리엄 셰익스피어", "easy",
    "햄릿, 로미오와 줄리엣을 쓴 영국의 대문호예요.", "ko")

# ========== 캐릭터 ==========
add("피카츄", ["pikachu"], "피카츄", "easy",
    "노란 몸에 번개 꼬리를 가진 포켓몬이에요. 피카피카 하며 전기를 써요.")
add("마리오", ["mario", "슈퍼 마리오"], "마리오 (게임 캐릭터)", "easy",
    "빨간 모자와 수염이 인상적인 닌텐도 게임 주인공이에요.")
add("루피", ["monkey d. luffy", "몽키 D. 루피", "luffy"], "몽키 D. 루피", "easy",
    "밀짚모자를 쓴 원피스 주인공이에요. 해적왕을 꿈꿔요.")
add("나루토", ["naruto", "우즈마키 나루토"], "우즈마키 나루토", "easy",
    "닌자 애니메이션의 주인공이에요. 호카게를 꿈꿔요.")
add("손오공", ["goku", "손오공 드래곤볼"], "손오공 (드래곤볼)", "easy",
    "드래곤볼의 주인공이에요. 모험하며 점점 강해지는 전사예요.")
add("엘사", ["elsa"], "엘사 (디즈니)", "easy",
    "겨울왕국의 여왕이에요. 얼음 마법을 써요.")
add("미키 마우스", ["mickey mouse", "미키마우스"], "미키 마우스", "easy",
    "디즈니를 대표하는 귀여운 쥐 캐릭터예요.")
add("해리 포터", ["harry potter", "해리포터"], "해리 포터", "easy",
    "이마에 번개 흉터가 있는 소년 마법사예요. 호그와트에 다녀요.")
add("스파이더맨", ["spider-man", "spider man"], "스파이더맨", "easy",
    "거미 능력으로 도시를 지키는 마블 히어로예요.")
add("아이언맨", ["iron man", "토니 스타크"], "아이언맨", "easy",
    "첨단 갑옷을 입고 나는 마블 히어로예요.")
add("배트맨", ["batman", "브루스 웨인"], "배트맨", "easy",
    "박쥐 모습으로 악당을 무찌르는 DC 히어로예요.")
add("슈퍼맨", ["superman"], "슈퍼맨", "easy",
    "망토를 두르고 하늘을 나는 DC 히어로예요.")
add("도라에몽", ["doraemon"], "도라에몽", "easy",
    "앞주머니에서 비밀 도구를 꺼내는 파란 고양이형 로봇이에요.")
add("짱구", ["crayon shin-chan", "신짱구"], "크레용 신짱", "easy",
    "장난꾸러기 유치원생 애니메이션 캐릭터예요.")
add("코난", ["detective conan", "에도가와 코난", "명탐정 코난"], "에도가와 코난", "easy",
    "어린이 몸에 갇힌 명탐정 애니메이션 주인공이에요.")
add("뽀로로", ["pororo", "포로로"], "뽀로로", "easy",
    "남극에 사는 귀여운 파란 펭귄 캐릭터예요.")
add("크롱", ["crong"], "크롱", "medium",
    "뽀로로의 초록 공룡 친구예요. 크롱크롱 하고 말해요.")
add("탄지로", ["tanjiro"], "카마도 탄지로", "easy",
    "귀멸의 칼날 주인공이에요. 여동생을 지키려 싸워요.")
add("소닉", ["sonic"], "소닉 더 헤지혹", "easy",
    "아주 빠른 파란 고슴도치 게임 캐릭터예요.")
add("링크", ["link"], "링크 (젤다의 전설)", "easy",
    "젤다의 전설에서 공주를 구하는 용사예요.")
add("미스터비스트", ["mrbeast", "mr beast"], "MrBeast", "easy",
    "거대한 도전과 기부 영상으로 유명한 세계적 유튜버예요.", "en")
add("허팝", ["heopop"], "허팝", "easy",
    "실험과 장난감 영상으로 유명한 한국 유튜버예요.")
add("도티", ["dotty"], "도티", "easy",
    "마인크래프트 영상으로 유명한 한국 유튜버예요.")


def http_json(url: str, retries: int = 4):
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=15) as res:
                return json.load(res)
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (429, 503):
                time.sleep(1.2 * (i + 1))
                continue
            raise
        except Exception as e:
            last = e
            time.sleep(0.4 * (i + 1))
    if last:
        raise last
    raise RuntimeError("http_json failed")


def summarize_hint(seed: str, extract: str, name: str) -> str:
    # 위키 요약은 이름 누출·한자 혼입이 많아, 검수된 seed 힌트만 사용
    base = (seed or "").strip().rstrip(".! ")
    if not base.endswith(("요", "다", "죠", "?", "!")):
        base = base + "예요"
    base = base.replace("예요예요", "예요").replace("요예요", "요")
    closing = "이 사람의 이름은 무엇일까요?"
    if any(k in base for k in ["그룹", "밴드", "걸그룹", "보이그룹"]):
        closing = "이 팀(그룹)의 이름은 무엇일까요?"
    elif any(k in base for k in ["캐릭터", "포켓몬", "히어로", "주인공"]):
        closing = "이 캐릭터의 이름은 무엇일까요?"
    hint = f"{base}. {closing}"
    return re.sub(r"\s+", " ", hint).replace("..", ".").strip()[:240]


def resolve_page(lang: str, title: str):
    url = f"https://{lang}.wikipedia.org/api/rest_v1/page/summary/{urllib.parse.quote(title)}"
    try:
        data = http_json(url)
    except Exception:
        return None
    if data.get("type") == "disambiguation":
        return None
    thumb = (data.get("thumbnail") or {}).get("source") or (data.get("originalimage") or {}).get("source") or ""
    if not thumb:
        return None
    return {
        "title": data.get("title") or title,
        "extract": data.get("extract") or "",
        "thumb": thumb,
        "lang": lang,
        "pageurl": (data.get("content_urls") or {}).get("desktop", {}).get("page") or "",
    }


def search_title(lang: str, query: str):
    api = (
        f"https://{lang}.wikipedia.org/w/api.php"
        f"?action=opensearch&search={urllib.parse.quote(query)}&limit=5&namespace=0&format=json"
    )
    try:
        data = http_json(api)
        titles = data[1] if isinstance(data, list) and len(data) > 1 else []
        return titles
    except Exception:
        return []


# 동음이의/썸네일 누락이 잦은 항목 → 영어 위키 제목 강제
WIKI_FORCE_EN = {
    "세븐틴": "Seventeen (South Korean band)",
    "스트레이 키즈": "Stray Kids",
    "아이들": "(G)I-dle",
    "엑소": "Exo",
    "트와이스": "Twice",
    "레드벨벳": "Red Velvet (group)",
    "아이브": "Ive (group)",
    "르세라핌": "Le Sserafim",
    "뉴진스": "NewJeans",
    "에스파": "Aespa",
    "블랙핑크": "Blackpink",
    "BTS": "BTS",
    "NCT": "NCT (group)",
    "엔하이픈": "Enhypen",
    "투모로우바이투게더": "Tomorrow X Together",
    "마이클 조던": "Michael Jordan",
    "르브론 제임스": "LeBron James",
    "스테판 커리": "Stephen Curry",
    "코비 브라이언트": "Kobe Bryant",
    "테일러 스위프트": "Taylor Swift",
    "메시": "Lionel Messi",
    "호날두": "Cristiano Ronaldo",
    "음바페": "Kylian Mbappé",
    "홀란": "Erling Haaland",
}


def process_one(row):
    name, aliases, lang, wiki, diff, seed = row
    aliases = [a for a in aliases if a and a.lower() != name.lower()]
    order = []
    if name in WIKI_FORCE_EN:
        order.append(("en", WIKI_FORCE_EN[name]))
    if wiki:
        order.append((lang, wiki))
        if lang == "ko":
            # 한국어 동음이의 대비 영문 별칭도
            for a in aliases:
                if re.search(r"[A-Za-z]", a):
                    order.append(("en", a))
    order.append(("ko", name))
    for a in aliases:
        if re.search(r"[A-Za-z]", a):
            order.append(("en", a))
        if re.search(r"[가-힣]", a):
            order.append(("ko", a))
    for qlang, q in [("en", aliases[0] if aliases else name), ("ko", name)]:
        for t in search_title(qlang, q)[:4]:
            order.append((qlang, t))

    seen = set()
    hit = None
    for lg, title in order:
        key = f"{lg}:{title.lower()}"
        if key in seen:
            continue
        seen.add(key)
        try:
            hit = resolve_page(lg, title)
        except Exception:
            hit = None
        if hit:
            break
        time.sleep(0.08)

    if not hit:
        return None

    image = f"https://wsrv.nl/?url={urllib.parse.quote(hit['thumb'], safe='')}&w=900&h=560&fit=cover&output=jpg"
    hint = summarize_hint(seed, "", name)
    return {
        "name": name,
        "aliases": aliases[:8],
        "hint": hint,
        "difficulty": diff,
        "wiki": hit["title"],
        "wikiLang": hit["lang"],
        "image": image,
    }


def main():
    print(f"seed={len(SEED)}")
    results = []
    fails = []
    # 429 방지: 낮은 동시성
    with ThreadPoolExecutor(max_workers=3) as ex:
        futs = {ex.submit(process_one, row): row[0] for row in SEED}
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
            if i % 20 == 0:
                print(f"progress {i}/{len(SEED)} ok={len(results)} fail={len(fails)}")
            time.sleep(0.05)

    order = {n: i for i, (n, *_rest) in enumerate(SEED)}
    results.sort(key=lambda x: order.get(x["name"], 9999))

    seen = set()
    uniq = []
    for it in results:
        if it["name"] in seen:
            continue
        seen.add(it["name"])
        uniq.append(it)

    OUT.write_text(
        "/**\n"
        f" * 유명인 타자 DB — {len(uniq)}명 (위키 사진 전수검증 · 검수 힌트)\n"
        " * 생성: scripts/rebuild_celebrities_quality.py\n"
        " */\n"
        "(function () {\n"
        "  window.SB_DATA = window.SB_DATA || {};\n"
        f"  window.SB_DATA.celebrities = {json.dumps(uniq, ensure_ascii=False, separators=(',', ':'))};\n"
        "})();\n",
        encoding="utf-8",
    )
    print(f"wrote {OUT} ok={len(uniq)} fail={len(fails)}")
    if fails:
        print("FAILS:", ", ".join(fails))
    for x in uniq[:8]:
        print("-", x["name"], "|", x["wikiLang"], x["wiki"], "|", x["hint"][:80])


if __name__ == "__main__":
    main()
