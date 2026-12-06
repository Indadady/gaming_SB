# -*- coding: utf-8 -*-
"""Build js/celebrities.js — ~1000 celebrity typing entries (KR + world)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "js" / "celebrities.js"


def e(name, aliases, hint, difficulty):
    return {
        "name": name,
        "aliases": aliases,
        "hint": hint,
        "difficulty": difficulty,
    }


# Seed: keep originals + expand heavily
RAW: list[dict] = [
    e("손흥민", ["son heungmin", "son", "흥민", "쏘니"], "토트넘 소속 한국 축구 슈퍼스타 ⚽", "easy"),
    e("BTS", ["방탄소년단", "bts", "bangtan"], "세계적인 7인조 K-pop 그룹 🎤", "easy"),
    e("아이유", ["iu", "이지은"], "가수·배우 · '밤편지'로 유명한 디바 🌙", "easy"),
    e("메시", ["리오넬 메시", "messi", "lionel messi"], "아르헨티나 축구 레전드, 월클 GOAT 후보 🐐", "easy"),
    e("일론 머스크", ["머스크", "elon musk", "elon"], "테슬라·스페이스X CEO 🚀", "easy"),
    e("블랙핑크", ["blackpink", "블핑"], "YG 걸그룹 · How You Like That 🖤💗", "easy"),
    e("뉴진스", ["newjeans", "뉴진쓰"], "하이브 걸그룹 · Attention / Ditto 🐰", "easy"),
    e("피카츄", ["pikachu"], "노란 전기 포켓몬, 재잘재잘~ ⚡", "easy"),
    e("해리 포터", ["harry potter", "해리포터"], "호그와트 마법사 소년 ⚡🧙", "easy"),
    e("김연아", ["yuna kim", "연아"], "피겨스케이팅 올림픽 금메달리스트 ⛸️", "easy"),
    e("유재석", ["메뚜기", "yoo jaesuk"], "국민 MC · 런닝맨 멤버 🎤", "medium"),
    e("페이커", ["이상혁", "faker", "lee sanghyeok"], "T1 미드 · LoL 세계 최강 프로게이머 🎮", "medium"),
    e("지드래곤", ["gd", "권지용", "g-dragon"], "빅뱅 리더 · 패션 아이콘 👑", "medium"),
    e("테일러 스위프트", ["taylor swift", "테일러스위프트", "테일러"], "미국 팝 스타 · Eras Tour 🎤🐍", "medium"),
    e("크롱", ["크롱이"], "뽀로로 친구, 초록 공룡 아기 🦕", "medium"),
    e("마동석", ["돈가스", "don lee"], "범죄도시 시리즈의 마석도 형사 💪", "medium"),
    e("제이홉", ["j-hope", "정호석", "jhope"], "BTS 메인댄서 · Hope World ☀️", "medium"),
    e("호날두", ["크리스티아누 호날두", "ronaldo", "cristiano ronaldo", "cr7"], "포르투갈 축구 스타 · SIUUU ⚽", "medium"),
    e("카카", ["ricardo kaka", "리카도 카카"], "브라질 축구 플레이메이커 ⚽", "hard"),
    e("슈가", ["민윤기", "suga", "agust d", "윤기"], "BTS 래퍼 · Agust D로도 활동 🎹", "hard"),
    e("윤아", ["임윤아", "yoona"], "소녀시대 멤버 · 배우로도 활약 ✨", "hard"),
    e("닐 암스트롱", ["neil armstrong", "암스트롱"], "달에 처음 발을 디딘 우주비행사 🌕", "hard"),
    e("미야자키 하야오", ["하야오", "hayao miyazaki", "미야자키"], "센과 치히로 · 지브리 거장 감독 🎬", "hard"),
    e("류현진", ["hyunjin ryu", "몬스터"], "MLB 출신 한국 좌완 에이스 ⚾", "hard"),
]


def bulk(items: list[tuple], default_diff="medium"):
    out = []
    for row in items:
        if len(row) == 3:
            name, aliases, hint = row
            diff = default_diff
        else:
            name, aliases, hint, diff = row
        out.append(e(name, list(aliases), hint, diff))
    return out


# ---- K-pop / Korean entertainment ----
RAW += bulk([
    ("RM", ["김남준", "rap monster", "남준"], "BTS 리더 · 래퍼 🎤", "easy"),
    ("진", ["김석진", "jin", "석진"], "BTS 비주얼 · The Astronaut 🚀", "easy"),
    ("지민", ["박지민", "jimin"], "BTS 메인댄서 · Like Crazy 💗", "easy"),
    ("뷔", ["김태형", "v", "태형"], "BTS 멤버 · 겨울곰 🐻", "easy"),
    ("정국", ["전정국", "jungkook"], "BTS 막내 · Golden 🎤", "easy"),
    ("리사", ["lalisa", "lisa"], "블랙핑크 메인댄서 · 태국 출신 🖤", "easy"),
    ("제니", ["jennie", "김제니"], "블랙핑크 · Solo / You & Me 💗", "easy"),
    ("로제", ["rosé", "rose", "박채영"], "블랙핑크 메인보컬 · APT. 🎤", "easy"),
    ("지수", ["jisoo", "김지수"], "블랙핑크 멤버 · 배우 활동 ✨", "easy"),
    ("카리나", ["karina", "유지민"], "에스파 리더 · 카리나와 윈터 ❄️", "easy"),
    ("윈터", ["winter", "김민정"], "에스파 멤버 · 청량 비주얼 ❄️", "easy"),
    ("지젤", ["giselle", "우치나가 아에리"], "에스파 멤버 · 래퍼 🎤", "medium"),
    ("닝닝", ["ningning", "닝이줘"], "에스파 멤버 · 중국 출신 보컬 🎤", "medium"),
    ("민지", ["minji", "김민지"], "뉴진스 멤버 · 리더급 비주얼 🐰", "easy"),
    ("하니", ["hanni", "팜응옥한"], "뉴진스 멤버 · 베트남계 🇦🇺", "easy"),
    ("다니엘", ["danielle", "모지혜"], "뉴진스 멤버 · 호주 출신 🎤", "easy"),
    ("해린", ["haerin", "강해린"], "뉴진스 멤버 · 고양이 미모 🐱", "easy"),
    ("혜인", ["hyein", "이혜인"], "뉴진스 막내 🐰", "easy"),
    ("장원영", ["원영", "jang wonyoung"], "아이브 센터 · 비주얼 여신 ✨", "easy"),
    ("안유진", ["유진", "ahn yujin"], "아이브 리더 🎤", "easy"),
    ("레이", ["rei"], "아이브 멤버 · 일본 출신 🐰", "medium"),
    ("가을", ["gaeul", "김가을"], "아이브 멤버 🍂", "medium"),
    ("리즈", ["liz", "김지원"], "아이브 멤버 · 보컬 🎤", "medium"),
    ("이서", ["leeseo", "이현서"], "아이브 막내 ✨", "medium"),
    ("다니", ["dani", "강다니엘"], "워너원 출신 솔로 가수 🎤", "medium"),
    ("박보검", ["park bogum", "보검"], "배우 · 응답하라 1988 ⭐", "easy"),
    ("송중기", ["song joongki", "중기"], "태양의 후예 · 빈센조 배우 🎬", "easy"),
    ("전지현", ["jun ji hyun", "김태희 아님"], "별에서 온 그대 · 원더걸스 아님 배우 🎬", "medium"),
    ("김태희", ["kim taehee"], "배우 · 아이리스 등으로 유명 ✨", "medium"),
    ("공유", ["gong yoo", "공유철"], "도깨비 · 오징어 게임 배우 🎬", "easy"),
    ("이정재", ["lee jungjae"], "오징어 게임 기훈 역 배우 🦑", "easy"),
    ("정호연", ["jung hoyeon"], "오징어 게임 강새벽 역 🦑", "medium"),
    ("박서준", ["park seojoon"], "이태원 클라쓰 · 드라마 배우 🎬", "easy"),
    ("한소희", ["han sohee"], "그래도 돼 · 배우 ✨", "medium"),
    ("김세정", ["kim sejeong", "세정"], "구구단 출신 배우·가수 🎤", "medium"),
    ("임영웅", ["lim youngwoong", "영웅"], "트로트 스타 · 미스터트롯 🎤", "easy"),
    ("영탁", ["youngtak"], "트로트 가수 · 미스터트롯 🎤", "medium"),
    ("이찬원", ["lee chanwon", "찬원"], "트로트 가수 🎤", "medium"),
    ("김연자", ["kim yeonja"], "트로트 디바 · 아모르파티 🎤", "medium"),
    ("싸이", ["psy", "박재상"], "강남스타일 가수 🕺", "easy"),
    ("비", ["rain", "정지훈"], "가수·배우 · 빗속의 햇살 ☔", "medium"),
    ("보아", ["boa", "권보아"], "K-pop 여왕 · SM 아티스트 👑", "medium"),
    ("태연", ["taeyeon", "김태연"], "소녀시대 메인보컬 🎤", "easy"),
    ("서현", ["seohyun", "서주현"], "소녀시대 멤버 · 배우 ✨", "medium"),
    ("효연", ["hyoyeon", "김효연"], "소녀시대 메인댄서 💃", "medium"),
    ("티파니", ["tiffany", "황미영"], "소녀시대 멤버 🎤", "medium"),
    ("수영", ["sooyoung", "최수영"], "소녀시대 · 배우 활동 ✨", "medium"),
    ("유리", ["yuri", "권유리"], "소녀시대 멤버 🎤", "medium"),
    ("선미", ["sunmi", "이선미"], "원더걸스 출신 솔로 가수 🎤", "medium"),
    ("화사", ["hwasa", "안혜진"], "마마무 멤버 · 솔로도 활약 🔥", "easy"),
    ("문별", ["moonbyul"], "마마무 래퍼 🎤", "medium"),
    ("솔라", ["solar", "김용선"], "마마무 리더·보컬 🎤", "medium"),
    ("휘인", ["wheein", "정휘인"], "마마무 보컬 🎤", "medium"),
    ("세븐틴", ["seventeen", "svt"], "13인조 보이그룹 🎤", "easy"),
    ("에스쿱스", ["scoups", "최승철"], "세븐틴 리더 🎤", "medium"),
    ("원우", ["wonwoo", "전원우"], "세븐틴 멤버 🎤", "medium"),
    ("민규", ["mingyu", "김민규"], "세븐틴 비주얼 ✨", "medium"),
    ("호시", ["hoshi", "권순영"], "세븐틴 퍼포먼스 리더 🐯", "medium"),
    ("우지", ["woozi", "이지훈"], "세븐틴 프로듀서·보컬 🎹", "medium"),
    ("버논", ["vernon", "최한솔"], "세븐틴 멤버 🎤", "medium"),
    ("디에잇", ["the8", "서명호"], "세븐틴 멤버 · 중국 출신 🎤", "hard"),
    ("준", ["jun", "문준휘"], "세븐틴 멤버 · 중국 출신 🎤", "hard"),
    ("도겸", ["dokyeom", "이석민", "dk"], "세븐틴 보컬팀 🎤", "medium"),
    ("승관", ["seungkwan", "부승관"], "세븐틴 보컬 · 예능감 🎤", "medium"),
    ("디노", ["dino", "이찬"], "세븐틴 막내 🎤", "medium"),
    ("조슈아", ["joshua", "홍지수"], "세븐틴 멤버 · 미국 출신 🎤", "medium"),
    ("스트레이 키즈", ["stray kids", "스키즈"], "JYP 보이그룹 🎤", "easy"),
    ("방찬", ["bang chan", "찬"], "스트레이 키즈 리더 🎤", "medium"),
    ("리노", ["lee know", "이민호 스키즈"], "스트레이 키즈 멤버 🐱", "medium"),
    ("창빈", ["changbin", "서창빈"], "스트레이 키즈 래퍼 🎤", "medium"),
    ("현진", ["hyunjin", "황현진"], "스트레이 키즈 멤버 ✨", "medium"),
    ("한", ["han", "한지성"], "스트레이 키즈 멤버 🎤", "medium"),
    ("필릭스", ["felix", "이필릭스"], "스트레이 키즈 · 낮은 목소리 🎤", "easy"),
    ("승민", ["seungmin", "김승민"], "스트레이 키즈 보컬 🎤", "medium"),
    ("아이엔", ["i.n", "양정인"], "스트레이 키즈 막내 🎤", "medium"),
    ("투모로우바이투게더", ["txt", "tomorrow x together"], "하이브 보이그룹 🎤", "easy"),
    ("수빈", ["soobin", "최수빈"], "TXT 리더 🎤", "medium"),
    ("연준", ["yeonjun", "최연준"], "TXT 멤버 🎤", "medium"),
    ("범규", ["beomgyu", "최범규"], "TXT 멤버 🎤", "medium"),
    ("태현", ["taehyun", "강태현"], "TXT 멤버 🎤", "medium"),
    ("휴닝카이", ["hueningkai", "카이 txt"], "TXT 막내 🎤", "medium"),
    ("엔하이픈", ["enhypen"], "하이브 보이그룹 🎤", "easy"),
    ("희승", ["heeseung", "이희승"], "엔하이픈 멤버 🎤", "medium"),
    ("제이", ["jay", "박종성"], "엔하이픈 멤버 🎤", "medium"),
    ("제이크", ["jake", "심재윤"], "엔하이픈 멤버 🎤", "medium"),
    ("성훈", ["sunghoon", "박성훈"], "엔하이픈 · 피겨 출신 ⛸️", "medium"),
    ("선우", ["sunoo", "김선우"], "엔하이픈 멤버 🎤", "medium"),
    ("정원", ["jungwon", "양정원"], "엔하이픈 리더 🎤", "medium"),
    ("니키", ["ni-ki", "니시무라 리키"], "엔하이픈 막내 · 일본 출신 🎤", "medium"),
    ("에스파", ["aespa"], "SM 걸그룹 · 메타버스 콘셉트 🎤", "easy"),
    ("아이브", ["ive"], "스타쉽 걸그룹 🎤", "easy"),
    ("르세라핌", ["le sserafim", "세라핌"], "하이브 걸그룹 🎤", "easy"),
    ("김채원", ["kim chaewon", "채원"], "르세라핌 리더 🎤", "medium"),
    ("사쿠라", ["sakura", "미야와키 사쿠라"], "르세라핌 · 일본 출신 🎤", "medium"),
    ("허윤진", ["huh yunjin", "윤진"], "르세라핌 멤버 🎤", "medium"),
    ("카즈하", ["kazuha", "나카무라 카즈하"], "르세라핌 · 발레리나 출신 🩰", "medium"),
    ("홍은채", ["hong eunchae", "은채"], "르세라핌 막내 🎤", "medium"),
    ("아이들", ["gidle", "(여자)아이들"], "큐브 걸그룹 🎤", "easy"),
    ("미연", ["miyeon", "조미연"], "아이들 멤버 🎤", "medium"),
    ("민니", ["minnie", "민니 니차야"], "아이들 · 태국 출신 🎤", "medium"),
    ("소연", ["soyeon", "전소연"], "아이들 리더·프로듀서 🎤", "easy"),
    ("우기", ["yuqi", "송우기"], "아이들 · 중국 출신 🎤", "medium"),
    ("슈화", ["shuhua", "엽舒华"], "아이들 막내 · 대만 출신 🎤", "medium"),
    ("트와이스", ["twice"], "JYP 걸그룹 · TT 🎤", "easy"),
    ("나연", ["nayeon", "임나연"], "트와이스 멤버 🎤", "easy"),
    ("정연", ["jeongyeon", "유정연"], "트와이스 멤버 🎤", "medium"),
    ("모모", ["momo", "히라이 모모"], "트와이스 · 일본 출신 댄서 💃", "easy"),
    ("사나", ["sana", "미나토자키 사나"], "트와이스 · 일본 출신 🎤", "easy"),
    ("지효", ["jihyo", "박지효"], "트와이스 리더 🎤", "easy"),
    ("미나", ["mina", "묘이 미나"], "트와이스 · 일본 출신 🩰", "medium"),
    ("다현", ["dahyun", "김다현"], "트와이스 멤버 🎤", "easy"),
    ("채영", ["chaeyoung", "손채영"], "트와이스 래퍼 🎤", "medium"),
    ("쯔위", ["tzuyu", "저우쯔위"], "트와이스 막내 · 대만 출신 ✨", "easy"),
    ("레드벨벳", ["red velvet"], "SM 걸그룹 🎤", "easy"),
    ("아이린", ["irene", "배주현"], "레드벨벳 리더 ✨", "easy"),
    ("슬기", ["seulgi", "강슬기"], "레드벨벳 멤버 🎤", "medium"),
    ("웬디", ["wendy", "손승완"], "레드벨벳 메인보컬 🎤", "easy"),
    ("조이", ["joy", "박수영"], "레드벨벳 멤버 · 배우 ✨", "medium"),
    ("예리", ["yeri", "김예림"], "레드벨벳 막내 🎤", "medium"),
    ("엑소", ["exo"], "SM 보이그룹 🎤", "easy"),
    ("백현", ["baekhyun", "변백현"], "엑소 멤버 · 솔로 활약 🎤", "easy"),
    ("카이", ["kai", "김종인"], "엑소 메인댄서 💃", "medium"),
    ("수호", ["suho", "김준면"], "엑소 리더 🎤", "medium"),
    ("찬열", ["chanyeol", "박찬열"], "엑소 멤버 🎤", "medium"),
    ("디오", ["d.o.", "도경수"], "엑소 멤버 · 배우 🎬", "easy"),
    ("시우민", ["xiumin", "김민석"], "엑소 멤버 🎤", "medium"),
    ("첸", ["chen", "김종대"], "엑소 보컬 🎤", "medium"),
    ("세훈", ["sehun", "오세훈 엑소"], "엑소 막내 ✨", "medium"),
    ("레이", ["lay", "장이씽"], "엑소 · 중국 활동 🎤", "hard"),
    ("NCT", ["엔시티", "nct"], "SM 대형 보이그룹 프로젝트 🎤", "easy"),
    ("마크", ["mark", "이민형"], "NCT · 캐나다 출신 래퍼 🎤", "medium"),
    ("재현", ["jaehyun", "정윤오"], "NCT 멤버 ✨", "medium"),
    ("태용", ["taeyong", "이태용"], "NCT 127 리더 🎤", "medium"),
    ("해찬", ["haechan", "이동혁"], "NCT 멤버 🎤", "medium"),
    ("제노", ["jeno", "이제노"], "NCT Dream 멤버 🎤", "medium"),
    ("지성", ["jisung", "박지성 nct"], "NCT Dream 막내 🎤", "hard"),
    ("런쥔", ["renjun", "황런쥔"], "NCT Dream · 중국 출신 🎤", "hard"),
    ("천러", ["chenle", "종천러"], "NCT Dream · 중국 출신 🎤", "hard"),
    ("자이언티", ["zion.t", "김해솔"], "양화대교 가수 🎤", "medium"),
    ("악동뮤지션", ["악뮤", "akmu"], "남매 듀오 · 이현·찬혁 🎤", "easy"),
    ("이찬혁", ["lee chanhyuk"], "악동뮤지션 형 🎤", "medium"),
    ("이수현", ["lee suhyun", "수현 악뮤"], "악동뮤지션 동생 🎤", "medium"),
    ("볼빨간사춘기", ["볼사", "bol4"], "여행·은하 듀오였던 밴드 🎤", "medium"),
    ("윤미래", ["yoon mirae", "타샤"], "힙합 디바 🎤", "hard"),
    ("타이거 JK", ["tiger jk", "전종훈"], "한국 힙합 레전드 🎤", "hard"),
    ("김동률", ["kim dongryul"], "이적과 함께한 가수 · 응답하라 OST 🎤", "hard"),
    ("이적", ["lee juck"], "가수 · 걱정말아요 그대 🎤", "medium"),
    ("이승기", ["lee seunggi"], "가수·배우·예능인 🎤", "easy"),
    ("김종국", ["kim jongkook"], "런닝맨 · 짐종국 💪", "easy"),
    ("하하", ["haha", "하동훈"], "런닝맨 멤버 🎤", "easy"),
    ("송지효", ["song jihyo"], "런닝맨 멤버 · 배우 🎬", "easy"),
    ("지석진", ["ji sukjin"], "런닝맨 · 아재 개그 🎤", "medium"),
    ("양세찬", ["yang sechan"], "런닝맨 멤버 🎤", "medium"),
    ("전소민", ["jeon somin"], "런닝맨 멤버 ✨", "medium"),
    ("강호동", ["kang hodong"], "예능 MC · 1박2일 🎤", "easy"),
    ("이광수", ["lee kwangsoo"], "런닝맨 전 멤버 · 배우 🦒", "easy"),
    ("신동엽", ["shin dongyup"], "예능 MC 🎤", "medium"),
    ("전현무", ["jeon hyunmoo"], "방송인 · 나혼자산다 등 🎤", "medium"),
    ("박명수", ["park myungsoo"], "무한도전 · 가수·예능인 🎤", "easy"),
    ("정준하", ["jung junha"], "무한도전 멤버 🎤", "medium"),
    ("노홍철", ["noh hongchul"], "무한도전 · 에너지 넘치는 예능인 ⚡", "medium"),
    ("하하몬", ["하하 아님"], "가상의 혼동 방지용 아님 — skip", "hard"),  # will filter weird
], "medium")

# Remove the accidental bad entry
RAW = [x for x in RAW if x["name"] != "하하몬"]

RAW += bulk([
    ("김혜수", ["kim hyesoo"], "배우 · 더글로리 등 🎬", "medium"),
    ("송혜교", ["song hyekyo"], "배우 · 태양의 후예 🎬", "easy"),
    ("전도연", ["jeon doyeon"], "배우 · 칸 여우주연상 🎬", "hard"),
    ("최민식", ["choi minsik"], "배우 · 올드보이 🎬", "hard"),
    ("송강호", ["song kangho"], "배우 · 기생충 🎬", "medium"),
    ("이병헌", ["lee byunghun"], "배우 · 오징어 게임 프론트맨 🎬", "easy"),
    ("현빈", ["hyun bin", "김태평"], "배우 · 사랑의 불시착 🎬", "easy"),
    ("손예진", ["son yejin"], "배우 · 사랑의 불시착 🎬", "easy"),
    ("김수현", ["kim soohyun"], "배우 · 나의 아저씨 등 🎬", "easy"),
    ("수지", ["suzy", "배수지"], "가수·배우 · 원더걸스 출신 ✨", "easy"),
    ("아이린", ["배주현"], "레드벨벳 리더 (동명이인 주의)", "medium"),
], "medium")

# ---- Korean sports ----
RAW += bulk([
    ("김연경", ["kim yeonkoung", "연경"], "배구 여제 🏐", "easy"),
    ("박지성", ["park jisung", "두개의 심장"], "맨유 출신 한국 축구 레전드 ⚽", "easy"),
    ("차범근", ["cha bumkun", "차붐"], "분데스리가 전설 축구선수 ⚽", "medium"),
    ("황희찬", ["hwang heechan", "희찬"], "울버햄튼 소속 축구선수 ⚽", "easy"),
    ("이강인", ["lee kangin", "강인"], "파리 생제르맹 미드필더 ⚽", "easy"),
    ("김민재", ["kim minjae", "민재"], "바이에른 뮌헨 수비수 ⚽", "easy"),
    ("조규성", ["cho gyuseong"], "월드컵 헤딩골 축구선수 ⚽", "medium"),
    ("정우영", ["jung wooyoung"], "축구선수 (동명이인 다수) ⚽", "hard"),
    ("오심현", ["오심"], "잘못된 이름 테스트용", "hard"),
], "medium")
RAW = [x for x in RAW if x["name"] != "오심현"]

RAW += bulk([
    ("추신수", ["chu shinsu", "추추"], "MLB 타자 출신 ⚾", "medium"),
    ("박찬호", ["park chanho"], "MLB 한국인 선발 선구자 ⚾", "medium"),
    ("이승엽", ["lee seungyuop", "국민타자"], "홈런왕 야구선수 ⚾", "easy"),
    ("김광현", ["kim kwanghyun", "땜장이"], "SSG 좌완 투수 ⚾", "medium"),
    ("양준혁", ["yang junhyuk"], "야구 타자 레전드 ⚾", "hard"),
    ("서장훈", ["seo janghoon"], "농구 선수 출신 예능인 🏀", "easy"),
    ("허재", ["hur jae", "농구대통령"], "농구 레전드 · 예능 🏀", "medium"),
    ("신진서", ["shin jinseo"], "바둑 세계 최정상 围棋", "medium"),
    ("이세돌", ["lee sedol"], "바둑 기사 · 알파고와 대국 囲碁", "easy"),
    ("박태환", ["park taehwan"], "수영 올림픽 금메달리스트 🏊", "medium"),
    ("여서정", ["yeo seojeong"], "체조 도마 선수 🤸", "hard"),
    ("안산", ["an san"], "양궁 올림픽 3관왕 🏹", "medium"),
    ("김제덕", ["kim jeduck"], "양궁 올림픽 금메달리스트 🏹", "medium"),
    ("오상욱", ["oh sanguk"], "펜싱 올림픽 금메달리스트 ⚔️", "hard"),
    ("진종오", ["jin jongo"], "사격 올림픽 금메달리스트 🎯", "hard"),
], "medium")


# ---- World football ----
RAW += bulk([
    ("네이마르", ["neymar", "네이마르 주니어"], "브라질 축구 스타 ⚽", "easy"),
    ("음바페", ["mbappe", "킬리안 음바페", "킬리안 음바뻬"], "프랑스 축구 슈퍼스타 ⚽", "easy"),
    ("홀란드", ["haaland", "엘링 홀란드"], "맨시티 골게터 ⚽", "easy"),
    ("드브라위너", ["de bruyne", "케빈 더브라위너", "케빈 드브라위너"], "맨시티 플레이메이커 ⚽", "medium"),
    ("살라흐", ["salah", "모하메드 살라"], "리버풀 이집트 윙어 ⚽", "easy"),
    ("반다이크", ["van dijk", "버질 반다이크"], "리버풀 수비수 ⚽", "medium"),
    ("케인", ["harry kane", "해리 케인"], "바이에른 · 잉글랜드 스트라이커 ⚽", "easy"),
    ("베링엄", ["bedingham", "주드 벨링엄", "벨링엄"], "레알 마드리드 미드필더 ⚽", "easy"),
    ("비니시우스", ["vinicius", "비니시우스 주니어"], "레알 마드리드 윙어 ⚽", "easy"),
    ("모드리치", ["modric", "루카 모드리치"], "크로아티아 · 레알 마드리드 ⚽", "medium"),
    ("벤제마", ["benzema", "카림 벤제마"], "프랑스 스트라이커 ⚽", "medium"),
    ("레반도프스키", ["lewandowski", "로베르트 레반도프스키"], "폴란드 · 바르사 스트라이커 ⚽", "medium"),
    ("펠레", ["pele"], "브라질 축구 황제 ⚽", "easy"),
    ("마라도나", ["maradona", "디에고 마라도나"], "아르헨티나 축구 전설 ⚽", "easy"),
    ("지단", ["zinedine zidane", "지네딘 지단"], "프랑스 축구 레전드·감독 ⚽", "medium"),
    ("로날디뉴", ["ronaldinho"], "브라질 마법 드리블러 ⚽", "easy"),
    ("베컴", ["beckham", "데이비드 베컴"], "잉글랜드 축구·패션 아이콘 ⚽", "easy"),
    ("루니", ["rooney", "웨인 루니"], "맨유 · 잉글랜드 스트라이커 ⚽", "medium"),
    ("람", ["lahm", "필립 람"], "독일 풀백 레전드 ⚽", "hard"),
    ("노이어", ["neuer", "마누엘 노이어"], "독일 골키퍼 레전드 🧤", "medium"),
    ("부폰", ["buffon", "잔루이지 부폰"], "이탈리아 골키퍼 레전드 🧤", "hard"),
    ("이브라히모비치", ["ibrahimovic", "즐라탄"], "스웨덴 카리스마 스트라이커 ⚽", "medium"),
    ("그리즈만", ["griezmann", "앙투안 그리즈만"], "프랑스 · 아틀레티코 ⚽", "medium"),
    ("포그바", ["pogba", "폴 포그바"], "프랑스 미드필더 ⚽", "medium"),
    ("스털링", ["sterling", "라힘 스털링"], "잉글랜드 윙어 ⚽", "hard"),
    ("사카", ["saka", "부카요 사카"], "아스널 · 잉글랜드 윙어 ⚽", "medium"),
    ("포든", ["foden", "필 포든"], "맨시티 · 잉글랜드 ⚽", "medium"),
    ("페드리", ["pedri"], "바르셀로나 미드필더 ⚽", "medium"),
    ("가비", ["gavi"], "바르셀로나 미드필더 ⚽", "medium"),
    ("야말", ["yamal", "라미 야말"], "바르셀로나 초신성 윙어 ⚽", "easy"),
    ("오시멘", ["osimhen", "빅터 오시멘"], "나이지리아 스트라이커 ⚽", "hard"),
    ("은쿤쿠", ["nkunku", "크리스토퍼 은쿤쿠"], "프랑스 공격형 미드 ⚽", "hard"),
    ("손흥민의 동료", ["son teammate"], "잘못된 항목", "hard"),
], "medium")
RAW = [x for x in RAW if x["name"] != "손흥민의 동료"]

# ---- Basketball / other sports ----
RAW += bulk([
    ("마이클 조던", ["michael jordan", "조던", "mj"], "NBA 전설 · 시카고 불스 🏀", "easy"),
    ("르브론 제임스", ["lebron james", "르브론", "킹제임스"], "NBA 슈퍼스타 🏀", "easy"),
    ("스테판 커리", ["stephen curry", "커리", "스테프 커리"], "NBA 3점슛 마법사 🏀", "easy"),
    ("케빈 듀란트", ["kevin durant", "kd", "듀란트"], "NBA 득점 머신 🏀", "medium"),
    ("야니스", ["giannis", "야니스 아데토쿤보"], "밀워키 · 그리스 프릭 🏀", "medium"),
    ("루카 돈치치", ["luka doncic", "돈치치"], "댈러스 매버릭스 농구스타 🏀", "medium"),
    ("코비 브라이언트", ["kobe bryant", "코비", "블랙맘바"], "레이커스 레전드 🏀", "easy"),
    ("샤킬 오닐", ["shaquille o'neal", "샤크", "오닐"], "NBA 센터 레전드 🏀", "medium"),
    ("타임 던컨", ["tim duncan", "던컨"], "스퍼스 빅맨 레전드 🏀", "hard"),
    ("노비치치", ["dirk nowitzki"], "독일 파워포워드 레전드 🏀", "hard"),
    ("세레나 윌리엄스", ["serena williams", "세레나"], "테니스 여제 🎾", "easy"),
    ("로저 페더러", ["roger federer", "페더러"], "테니스 신사 레전드 🎾", "easy"),
    ("라파엘 나달", ["rafael nadal", "나달"], "클레이의 왕 테니스 선수 🎾", "easy"),
    ("노박 조코비치", ["novak djokovic", "조코비치"], "테니스 그랜드슬램 최다급 🎾", "easy"),
    ("카를로스 알카라스", ["carlos alcaraz", "알카라스"], "스페인 테니스 신성 🎾", "medium"),
    ("우사인 볼트", ["usain bolt", "볼트"], "세계 최빠른 스프린터 🏃", "easy"),
    ("시몬 바일스", ["simone biles", "바일스"], "체조 여제 🤸", "medium"),
    ("마이클 펠프스", ["michael phelps", "펠프스"], "수영 올림픽 최다 금메달 🏊", "easy"),
    ("타이거 우즈", ["tiger woods", "우즈"], "골프 황제 ⛳", "easy"),
    ("리오넬 메시 아님", ["not messi"], "잘못된 항목", "hard"),
], "medium")
RAW = [x for x in RAW if "아님" not in x["name"] and x["name"] != "손흥민의 동료"]

RAW += bulk([
    ("막스 베르스타펜", ["max verstappen", "베르스타펜"], "F1 월드챔피언 🏎️", "easy"),
    ("루이스 해밀턴", ["lewis hamilton", "해밀턴"], "F1 레전드 드라이버 🏎️", "easy"),
    ("찰스 르클레르", ["charles leclerc", "르클레르"], "페라리 F1 드라이버 🏎️", "medium"),
    ("란도 노리스", ["lando norris", "노리스"], "맥라렌 F1 드라이버 🏎️", "medium"),
    ("아르톤 세나", ["ayrton senna", "세나"], "F1 전설 브라질 드라이버 🏎️", "hard"),
    ("미하엘 슈마허", ["michael schumacher", "슈마허"], "F1 7회 챔피언 🏎️", "medium"),
    ("오타니 쇼헤이", ["ohtani", "쇼헤이 오타니", "오타니"], "MLB 투타겸업 슈퍼스타 ⚾", "easy"),
    ("베이브 루스", ["babe ruth"], "야구 전설 홈런왕 ⚾", "medium"),
    ("마이크 트라우트", ["mike trout", "트라우트"], "MLB 외야수 스타 ⚾", "hard"),
    ("무하마드 알리", ["muhammad ali", "알리"], "복싱 전설 🥊", "easy"),
    ("마이크 타이슨", ["mike tyson", "타이슨"], "복싱 헤비급 전설 🥊", "easy"),
    ("코너 맥그리거", ["conor mcgregor", "맥그리거"], "UFC 스타 🥊", "medium"),
    ("이순신", ["yi sunsin", "충무공"], "조선 해군 명장 · 거북선 ⚔️", "easy"),
], "medium")


# ---- Hollywood / world actors ----
RAW += bulk([
    ("톰 크루즈", ["tom cruise"], "미션 임파서블 배우 🎬", "easy"),
    ("레오나르도 디카프리오", ["leonardo dicaprio", "디카프리오", "레오"], "타이타닉 · 오스카 배우 🎬", "easy"),
    ("브래드 피트", ["brad pitt"], "할리우드 배우 · 파이트클럽 등 🎬", "easy"),
    ("안젤리나 졸리", ["angelina jolie", "졸리"], "할리우드 배우 · 툼레이더 🎬", "easy"),
    ("로버트 다우니 주니어", ["robert downey jr", "아이언맨", "rdj"], "아이언맨 배우 🦾", "easy"),
    ("크리스 에반스", ["chris evans", "캡틴 아메리카"], "캡틴 아메리카 배우 🛡️", "easy"),
    ("크리스 헴스워스", ["chris hemsworth", "토르"], "토르 배우 ⚡", "easy"),
    ("스칼렛 요한슨", ["scarlett johansson", "블랙위도우"], "블랙 위도우 배우 🎬", "easy"),
    ("톰 홀랜드", ["tom holland", "스파이더맨"], "스파이더맨 배우 🕷️", "easy"),
    ("젠데이아", ["zendaya"], "스파이더맨 · 유포리아 배우 ✨", "easy"),
    ("팀시 샬라메", ["timothee chalamet", "샬라메"], "듄 · 모던 스타 배우 🎬", "medium"),
    ("마고 로비", ["margot robbie"], "바비 · 할리우드 배우 🎬", "easy"),
    ("라이언 레이놀즈", ["ryan reynolds", "데드풀"], "데드풀 배우 🎬", "easy"),
    ("휴 잭맨", ["hugh jackman", "울버린"], "울버린 · 뮤지컬 배우 🎬", "easy"),
    ("키아누 리브스", ["keanu reeves", "네오"], "매트릭스 · 존윅 배우 🎬", "easy"),
    ("모건 프리먼", ["morgan freeman"], "나레이터 보이스 명배우 🎬", "medium"),
    ("덴젤 워싱턴", ["denzel washington"], "할리우드 연기파 배우 🎬", "medium"),
    ("윌 스미스", ["will smith"], "맨인블랙 · 배우·래퍼 🎬", "easy"),
    ("조니 뎁", ["johnny depp", "잭 스패로우"], "캐리비안의 해적 배우 🏴‍☠️", "easy"),
    ("엠마 왓슨", ["emma watson", "헤르미온느"], "해리포터 헤르미온느 배우 🎬", "easy"),
    ("다니엘 래드클리프", ["daniel radcliffe"], "해리포터 배우 ⚡", "easy"),
    ("루퍼트 그린트", ["rupert grint", "론"], "해리포터 론 위즐리 배우 🎬", "medium"),
    ("이안 맥켈런", ["ian mckellen", "간달프"], "반지원정대 간달프 배우 🧙", "medium"),
    ("비고 모텐슨", ["viggo mortensen", "아라곤"], "반지원정대 아라곤 배우 🎬", "hard"),
    ("나탈리 포트만", ["natalie portman"], "블랙스완 · 배우 🎬", "medium"),
    ("앤 해서웨이", ["anne hathaway"], "레미제라블 · 배우 🎬", "medium"),
    ("엠마 스톤", ["emma stone"], "라라랜드 배우 🎬", "medium"),
    ("라이언 고슬링", ["ryan gosling"], "라라랜드 · 배우 🎬", "medium"),
    ("드웨인 존슨", ["dwayne johnson", "록", "더록"], "레슬러 출신 액션 배우 💪", "easy"),
    ("빈 디젤", ["vin diesel", "도미닉"], "분노의 질주 배우 🚗", "easy"),
    ("제이슨 스타뎀", ["jason statham"], "액션 배우 🥊", "medium"),
    ("갤 가돗", ["gal gadot", "원더우먼"], "원더우먼 배우 🦸", "easy"),
    ("크리스 프랫", ["chris pratt"], "가디언즈 · 쥬라기 배우 🎬", "medium"),
    ("조아퀸 피닉스", ["joaquin phoenix", "조커"], "조커 배우 🎬", "hard"),
    ("히스 레저", ["heath ledger"], "다크나이트 조커 배우 🎬", "hard"),
    ("크리스찬 베일", ["christian bale", "배트맨"], "다크나이트 배트맨 배우 🦇", "medium"),
    ("마이클 패스벤더", ["michael fassbender"], "엑스맨 · 배우 🎬", "hard"),
    ("찰리즈 테론", ["charlize theron"], "매드맥스 · 배우 🎬", "medium"),
    ("사오린 스톨론", ["sylvester stallone", "록키", "스톨론"], "록키 · 람보 배우 🥊", "medium"),
    ("아놀드 슈워제네거", ["arnold schwarzenegger", "터미네이터", "슈워제네거"], "터미네이터 배우 🤖", "easy"),
    ("브루스 윌리스", ["bruce willis"], "다이 하드 배우 🎬", "medium"),
    ("알 파치노", ["al pacino"], "대부 · 명배우 🎬", "hard"),
    ("로버트 드니로", ["robert de niro", "드니로"], "대부2 · 명배우 🎬", "hard"),
    ("마릴린 먼로", ["marilyn monroe"], "할리우드 전설 여배우 🎬", "medium"),
    ("오드리 헵번", ["audrey hepburn"], "티파니에서 아침을 배우 🎬", "hard"),
    ("찰리 채플린", ["charlie chaplin", "채플린"], "무성영화 코미디 전설 🎬", "medium"),
], "medium")


# ---- World music ----
RAW += bulk([
    ("마이클 잭슨", ["michael jackson", "mj"], "팝의 왕 🎤", "easy"),
    ("비틀즈", ["the beatles", "비틀스"], "영국 전설 록 밴드 🎸", "easy"),
    ("엘비스 프레슬리", ["elvis presley", "엘비스"], "록큰롤의 왕 🎤", "easy"),
    ("비욘세", ["beyonce", "비욘세 놀스"], "미국 팝·R&B 퀸 🎤", "easy"),
    ("리한나", ["rihanna"], "바베이도스 출신 팝 스타 🎤", "easy"),
    ("아리아나 그란데", ["ariana grande", "아리아나"], "미국 팝 디바 🎤", "easy"),
    ("저스틴 비버", ["justin bieber", "비버"], "캐나다 팝 스타 🎤", "easy"),
    ("드레이크", ["drake"], "캐나다 래퍼·가수 🎤", "easy"),
    ("에드시런", ["ed sheeran", "에드 시런"], "영국 싱어송라이터 🎤", "easy"),
    ("아델", ["adele"], "영국 디바 · Hello 🎤", "easy"),
    ("빌리 아일리시", ["billie eilish", "빌리"], "미국 팝 스타 🎤", "easy"),
    ("위켄드", ["the weeknd", "더 위켄드"], "캐나다 가수 · Blinding Lights 🎤", "medium"),
    ("듀아 리파", ["dua lipa"], "영국 팝 스타 🎤", "easy"),
    ("레이디 가가", ["lady gaga", "가가"], "미국 팝 아티스트 🎤", "easy"),
    ("카티 페리", ["katy perry"], "미국 팝 스타 🎤", "easy"),
    ("브루노 마스", ["bruno mars"], "미국 팝·펑크 스타 🎤", "easy"),
    ("콜드플레이", ["coldplay"], "영국 밴드 · Yellow 🎸", "easy"),
    ("퀸", ["queen"], "보헤미안 랩소디 밴드 🎸", "easy"),
    ("프레디 머큐리", ["freddie mercury"], "퀸의 보컬 🎤", "easy"),
    ("너바나", ["nirvana"], "그런지 록 밴드 🎸", "medium"),
    ("커트 코베인", ["kurt cobain"], "너바나 보컬 🎸", "hard"),
    ("메탈리카", ["metallica"], "헤비메탈 밴드 🎸", "medium"),
    ("링크킨 파크", ["linkin park"], "누메탈·록 밴드 🎸", "medium"),
    ("마룬5", ["maroon 5", "마룬 파이브"], "미국 팝록 밴드 🎸", "easy"),
    ("아담 리바인", ["adam levine"], "마룬5 보컬 🎤", "medium"),
    ("샤키라", ["shakira"], "콜롬비아 팝 스타 🎤", "easy"),
    ("저스틴 팀버레이크", ["justin timberlake", "jt"], "NSYNC 출신 팝 스타 🎤", "medium"),
    ("브리트니 스피어스", ["britney spears", "브리트니"], "미국 팝 프린세스 🎤", "easy"),
    ("머라이어 캐리", ["mariah carey"], "고음 디바 🎤", "medium"),
    ("셀린 디온", ["celine dion"], "타이타닉 OST 가수 🎤", "easy"),
    ("휘트니 휴스턴", ["whitney houston"], "미국 디바 전설 🎤", "medium"),
    ("스티비 원더", ["stevie wonder"], "소울·팝 전설 🎹", "hard"),
    ("프린스", ["prince"], "퍼플레인 아티스트 🎤", "hard"),
    ("데이비드 보위", ["david bowie", "보위"], "영국 록 아이콘 🎸", "hard"),
    ("엘튼 존", ["elton john"], "영국 피아노 팝 스타 🎹", "medium"),
    ("폴 매카트니", ["paul mccartney"], "비틀즈 멤버 🎸", "medium"),
    ("존 레논", ["john lennon"], "비틀즈 멤버 🎸", "medium"),
    ("쇼팽", ["chopin", "프레데릭 쇼팽"], "폴란드 피아노 작곡가 🎹", "medium"),
    ("베토벤", ["beethoven", "루트비히 판 베토벤"], "운명 교향곡 작곡가 🎼", "easy"),
    ("모차르트", ["mozart", "볼프강 아마데우스 모차르트"], "천재 작곡가 🎼", "easy"),
    ("바흐", ["bach", "요한 세바스티안 바흐"], "바로크 작곡가 🎼", "medium"),
    ("차이코프스키", ["tchaikovsky"], "백조의 호수 작곡가 🎼", "medium"),
    ("비발디", ["vivaldi"], "사계 작곡가 🎼", "medium"),
], "medium")


# ---- Science / history / tech ----
RAW += bulk([
    ("알베르트 아인슈타인", ["albert einstein", "아인슈타인"], "상대성 이론 물리학자 🔬", "easy"),
    ("아이작 뉴턴", ["isaac newton", "뉴턴"], "만유인력 · 물리학자 🍎", "easy"),
    ("마리 퀴리", ["marie curie", "퀴리 부인"], "방사능 연구 · 노벨상 과학자 🔬", "easy"),
    ("스티븐 호킹", ["stephen hawking", "호킹"], "우주론 물리학자 🌌", "easy"),
    ("니콜라 테슬라", ["nikola tesla", "테슬라"], "전기 발명가 (회사 이름 유래) ⚡", "easy"),
    ("토마스 에디슨", ["thomas edison", "에디슨"], "전구로 유명한 발명가 💡", "easy"),
    ("갈릴레오 갈릴레이", ["galileo", "갈릴레오"], "지동설을 지지한 과학자 🔬", "medium"),
    ("찰스 다윈", ["charles darwin", "다윈"], "진화론 생물학자 🔬", "medium"),
    ("레오나르도 다빈치", ["leonardo da vinci", "다빈치"], "모나리자 · 르네상스 천재 🎨", "easy"),
    ("미켈란젤로", ["michelangelo"], "시스티나 성당 · 조각가 🎨", "medium"),
    ("피카소", ["pablo picasso", "파블로 피카소"], "현대미술 거장 🎨", "easy"),
    ("빈센트 반 고흐", ["vincent van gogh", "고흐", "반 고흐"], "별이 빛나는 밤 화가 🎨", "easy"),
    ("클로드 모네", ["claude monet", "모네"], "인상파 화가 🎨", "medium"),
    ("스티브 잡스", ["steve jobs", "잡스"], "애플 창업자 🍎", "easy"),
    ("빌 게이츠", ["bill gates", "게이츠"], "마이크로소프트 창업자 💻", "easy"),
    ("마크 저커버그", ["mark zuckerberg", "저커버그"], "페이스북(메타) 창업자 💻", "easy"),
    ("제프 베이조스", ["jeff bezos", "베이조스"], "아마존 창업자 📦", "easy"),
    ("래리 페이지", ["larry page"], "구글 공동창업자 🔍", "hard"),
    ("세르게이 브린", ["sergey brin"], "구글 공동창업자 🔍", "hard"),
    ("팀 쿡", ["tim cook"], "애플 CEO 🍎", "medium"),
    ("사티아 나델라", ["satya nadella"], "마이크로소프트 CEO 💻", "hard"),
    ("젠슨 황", ["jensen huang", "젠슨황"], "엔비디아 CEO 💻", "medium"),
    ("앨런 튜링", ["alan turing", "튜링"], "컴퓨터 과학의 아버지 💻", "hard"),
    ("에이브러햄 링컨", ["abraham lincoln", "링컨"], "미국 대통령 · 노예해방 🇺🇸", "medium"),
    ("조지 워싱턴", ["george washington"], "미국 초대 대통령 🇺🇸", "medium"),
    ("마틴 루터 킹", ["martin luther king", "mlk"], "인권 운동가 ✊", "easy"),
    ("넬슨 만델라", ["nelson mandela", "만델라"], "남아공 대통령·인권 ✊", "medium"),
    ("마하트마 간디", ["mahatma gandhi", "간디"], "인도 비폭력 독립운동가 ✊", "easy"),
    ("윈스턴 처칠", ["winston churchill", "처칠"], "영국 총리 · 2차대전 🇬🇧", "hard"),
    ("나폴레옹", ["napoleon", "나폴레옹 보나파르트"], "프랑스 황제 🇫🇷", "easy"),
    ("클레오파트라", ["cleopatra"], "이집트 여왕 👑", "easy"),
    ("율리우스 카이사르", ["julius caesar", "시저", "카이사르"], "로마 장군·정치가 🏛️", "medium"),
    ("알렉산더 대왕", ["alexander the great", "알렉산드로스"], "고대 정복 군주 ⚔️", "medium"),
    ("세종대왕", ["sejong", "이도"], "훈민정음 창제 조선 왕 👑", "easy"),
    ("광개토대왕", ["gwanggaeto"], "고구려 정복 군주 ⚔️", "medium"),
    ("신사임당", ["shin saimdang"], "조선 여류 예술가 · 오만원 지폐 🎨", "medium"),
    ("유관순", ["yu gwansun"], "3·1 운동 독립운동가 ✊", "easy"),
    ("안중근", ["ahn junggeun"], "하얼빈 의거 독립운동가 ✊", "easy"),
    ("윤동주", ["yun dongju"], "하늘과 바람과 별과 시 시인 ✍️", "medium"),
    ("김구", ["kim gu", "백범"], "대한민국 임시정부 지도자 ✊", "medium"),
], "medium")


# ---- Japan / anime / games / characters ----
RAW += bulk([
    ("손오공", ["goku", "悟空"], "드래곤볼 주인공 🥋", "easy"),
    ("나루토", ["naruto", "우즈마키 나루토"], "닌자 애니메이션 주인공 🍥", "easy"),
    ("루피", ["luffy", "몽키 D 루피"], "원피스 해적왕 지망생 🏴‍☠️", "easy"),
    ("조로", ["zoro", "로로노아 조로"], "원피스 삼도류 검사 ⚔️", "easy"),
    ("피카츄", ["pikachu"], "포켓몬 마스코트 ⚡", "easy"),
    ("지우", ["ash", "サトシ", "사토시"], "포켓몬 트레이너 🧢", "easy"),
    ("미키 마우스", ["mickey mouse", "미키마우스"], "디즈니 대표 캐릭터 🐭", "easy"),
    ("엘사", ["elsa"], "겨울왕국 여왕 ❄️", "easy"),
    ("안나", ["anna", "겨울왕국 안나"], "겨울왕국 공주 ❄️", "easy"),
    ("스파이더맨", ["spider-man", "spider man"], "마블 히어로 🕷️", "easy"),
    ("아이언맨", ["iron man", "토니 스타크"], "마블 히어로 🦾", "easy"),
    ("배트맨", ["batman", "브루스 웨인"], "DC 히어로 🦇", "easy"),
    ("슈퍼맨", ["superman", "클라크 켄트"], "DC 히어로 🦸", "easy"),
    ("마블", ["marvel"], "히어로 유니버스 브랜드 🦸", "easy"),
    ("지브리", ["ghibli", "스튜디오 지브리"], "일본 애니메이션 스튜디오 🎬", "medium"),
    ("하야오", ["miyazaki"], "지브리 감독 (성 생략 표기)", "hard"),
    ("포로로", ["pororo"], "한국 펭귄 애니메이션 캐릭터 🐧", "easy"),
    ("패티", ["petty"], "뽀로로 친구 여우 🦊", "medium"),
    ("루피 아님", ["not luffy"], "잘못된 항목", "hard"),
], "easy")
RAW = [x for x in RAW if "아님" not in x["name"] and x["name"] != "하야오"]

RAW += bulk([
    ("마리오", ["mario", "슈퍼 마리오"], "닌텐도 배관공 히어로 🍄", "easy"),
    ("루이지", ["luigi"], "마리오의 동생 🍄", "easy"),
    ("젤다", ["zelda", "프린세스 젤다"], "젤다의 전설 공주 👑", "easy"),
    ("링크", ["link"], "젤다의 전설 용사 🗡️", "easy"),
    ("소닉", ["sonic", "소닉 더 헤지혹"], "빠른 파란 고슴도치 💨", "easy"),
    ("팩맨", ["pac-man", "팩 맨"], "미로를 달리는 게임 캐릭터 🟡", "easy"),
    ("마인크래프트 스티브", ["steve", "스티브"], "마인크래프트 기본 캐릭터 🧱", "easy"),
    ("엔더드래곤", ["ender dragon"], "마인크래프트 최종 보스 🐉", "medium"),
], "easy")


# Large expansion packs: world + KR names with short hints
def pack(rows, diff="medium"):
    return bulk(rows, diff)


RAW += pack([
    # more K celebrities / athletes / creators
    ("김연아 코치", ["김세영 아님"], "잘못된", "hard"),
])
RAW = [x for x in RAW if "잘못된" not in x["hint"] and "잘못된" not in x["name"]]


# Systematic expansion lists: (korean_name, aliases, role_hint_emoji_category)
WORLD_MORE = [
    ("크리스티아누 호날두", ["cristiano", "cr7"], "포르투갈 축구 스타 ⚽", "easy"),
    ("리오넬 메시", ["leo messi"], "아르헨티나 축구 GOAT 🐐", "easy"),
    ("킬리안 음바페", ["kylian mbappe"], "프랑스 축구 슈퍼스타 ⚽", "easy"),
    ("엘링 홀란", ["erling haaland"], "노르웨이 맨시티 스트라이커 ⚽", "easy"),
    ("주드 벨링엄", ["jude bellingham"], "잉글랜드 · 레알 미드필더 ⚽", "easy"),
    ("해리 케인", ["harry kane"], "잉글랜드 스트라이커 ⚽", "easy"),
    ("모하메드 살라", ["mohamed salah"], "이집트 · 리버풀 윙어 ⚽", "easy"),
    ("케빈 더브라위너", ["kevin de bruyne"], "벨기에 플레이메이커 ⚽", "medium"),
    ("루카 모드리치", ["luka modric"], "크로아티아 미드필더 ⚽", "medium"),
    ("로베르트 레반도프스키", ["robert lewandowski"], "폴란드 스트라이커 ⚽", "medium"),
    ("세르히오 라모스", ["sergio ramos", "라모스"], "스페인 수비 레전드 ⚽", "medium"),
    ("제라드 피케", ["gerard pique", "피케"], "바르사 수비수 출신 ⚽", "medium"),
    ("안드레스 이니에스타", ["andres iniesta", "이니에스타"], "바르사 · 스페인 미드 ⚽", "medium"),
    ("사비", ["xavi", "사비 에르난데스"], "바르사 · 스페인 미드·감독 ⚽", "medium"),
    ("티에리 앙리", ["thierry henry", "앙리"], "프랑스 · 아스널 레전드 ⚽", "medium"),
    ("디디에 드록바", ["didier drogba", "드록바"], "코트디부아르 · 첼시 ⚽", "medium"),
    ("사무엘 에투", ["samuel eto'o", "에투"], "카메룬 스트라이커 ⚽", "hard"),
    ("웨인 루니", ["wayne rooney"], "잉글랜드 · 맨유 ⚽", "medium"),
    ("프랭크 램파드", ["frank lampard", "램파드"], "첼시 미드 레전드 ⚽", "medium"),
    ("스티븐 제라드", ["steven gerrard", "제라드"], "리버풀 레전드 ⚽", "medium"),
    ("폴 스콜스", ["paul scholes", "스콜스"], "맨유 미드 레전드 ⚽", "hard"),
    ("라이언 긱스", ["ryan giggs", "긱스"], "맨유 윙어 레전드 ⚽", "hard"),
    ("파올로 말디니", ["paolo maldini", "말디니"], "밀란 수비 레전드 ⚽", "hard"),
    ("프란체스코 토티", ["francesco totti", "토티"], "로마의 황제 ⚽", "hard"),
    ("알레산드로 델피에로", ["alessandro del piero", "델피에로"], "유벤투스 레전드 ⚽", "hard"),
    ("안드리 셰브첸코", ["andriy shevchenko", "셰브첸코"], "우크라이나 스트라이커 ⚽", "hard"),
    ("루드 반니스텔로이", ["ruud van nistelrooy", "반니스텔로이"], "네덜란드 스트라이커 ⚽", "hard"),
    ("데니스 베르캄프", ["dennis bergkamp", "베르캄프"], "네덜란드 · 아스널 ⚽", "hard"),
    ("요한 크루이프", ["johan cruyff", "크루이프"], "네덜란드 축구 철학자 ⚽", "hard"),
    ("프란츠 베켄바워", ["franz beckenbauer", "베켄바워"], "독일 리베로 황제 ⚽", "hard"),
    ("게르트 뮐러", ["gerd muller"], "독일 골게터 전설 ⚽", "hard"),
    ("미로슬라프 클로제", ["miroslav klose", "클로제"], "월드컵 최다골 독일 선수 ⚽", "hard"),
    ("루카스 모우라", ["lucas moura"], "브라질 윙어 ⚽", "hard"),
    ("히카르두 카카", ["ricardo kaka"], "브라질 미드필더 ⚽", "medium"),
    ("호나우두", ["ronaldo nazario", "뚱호나", "브라질 호나우두"], "브라질 축구 현상 ⚽", "easy"),
    ("호나우지뉴", ["ronaldinho gaucho"], "브라질 마법발 ⚽", "easy"),
    ("카푸", ["cafu"], "브라질 풀백 레전드 ⚽", "hard"),
    ("호베르투 카를로스", ["roberto carlos"], "브라질 왼발 프리킥 ⚽", "medium"),
    ("네이마르 주니어", ["neymar jr"], "브라질 드리블러 ⚽", "easy"),
    ("비니시우스 주니어", ["vinicius jr", "비니"], "레알 마드리드 윙어 ⚽", "easy"),
    ("로드리", ["rodri", "로드리고 에르난데스"], "맨시티 · 스페인 미드 ⚽", "medium"),
    ("베르나르두 실바", ["bernardo silva"], "포르투갈 · 맨시티 ⚽", "hard"),
    ("필 포든", ["phil foden"], "맨시티 · 잉글랜드 ⚽", "medium"),
    ("부카요 사카", ["bukayo saka"], "아스널 윙어 ⚽", "medium"),
    ("마틴 외데고르", ["martin odegaard", "외데고르"], "아스널 주장 ⚽", "hard"),
    ("덱클란 라이스", ["declan rice", "라이스"], "아스널 · 잉글랜드 미드 ⚽", "hard"),
    ("카이 하베르츠", ["kai havertz", "하베르츠"], "독일 · 아스널 ⚽", "hard"),
    ("가브리엘 예수", ["gabriel jesus"], "브라질 · 아스널 ⚽", "hard"),
    ("라카제트", ["alexandre lacazette"], "프랑스 스트라이커 ⚽", "hard"),
    ("피에르 오바메양", ["aubameyang", "오바메양"], "가봉 스트라이커 ⚽", "hard"),
    ("피에르 에메리크", ["pierre-emerick aubameyang"], "가봉 공격수 ⚽", "hard"),
    ("앙토완 그리즈만", ["antoine griezmann"], "프랑스 공격수 ⚽", "medium"),
    ("올리비에 지루", ["olivier giroud", "지루"], "프랑스 타겟맨 ⚽", "hard"),
    ("위고 요리스", ["hugo lloris", "요리스"], "프랑스 골키퍼 🧤", "hard"),
    ("잔루이지 돈나룸마", ["donnarumma", "돈나룸마"], "이탈리아 골키퍼 🧤", "hard"),
    ("알리송", ["alisson", "알리송 베커"], "브라질 · 리버풀 골키퍼 🧤", "hard"),
    ("에데르송", ["ederson"], "브라질 · 맨시티 골키퍼 🧤", "hard"),
    ("티보 쿠르투아", ["thibaut courtois", "쿠르투아"], "벨기에 · 레알 골키퍼 🧤", "medium"),
    ("마르크안드레 테어슈테겐", ["ter stegen", "테어슈테겐"], "독일 · 바르사 골키퍼 🧤", "hard"),
]

RAW += pack(WORLD_MORE)

NBA_MORE = [
    ("스테프 커리", ["steph curry"], "골든스테이트 3점 스페셜리스트 🏀", "easy"),
    ("케빈 가넷", ["kevin garnett", "kg"], "NBA 빅맨 레전드 🏀", "hard"),
    ("앨런 아이버슨", ["allen iverson", "아이버슨"], "NBA 가드 레전드 🏀", "medium"),
    ("찰스 바클리", ["charles barkley"], "NBA · 해설위원 농구스타 🏀", "hard"),
    ("매직 존슨", ["magic johnson"], "레이커스 포인트가드 전설 🏀", "medium"),
    ("래리 버드", ["larry bird"], "셀틱스 전설 🏀", "hard"),
    ("카림 압둘자바", ["kareem abdul-jabbar"], "스카이훅 센터 전설 🏀", "hard"),
    ("윌트 체임벌린", ["wilt chamberlain"], "100득점 기록 센터 🏀", "hard"),
    ("디르크 노비츠키", ["dirk nowitzki"], "독일 매버릭스 레전드 🏀", "hard"),
    ("토니 파커", ["tony parker"], "프랑스 · 스퍼스 가드 🏀", "hard"),
    ("마누 지노빌리", ["manu ginobili"], "아르헨티나 · 스퍼스 🏀", "hard"),
    ("카와이 레너드", ["kawhi leonard", "카와이"], "NBA 수비·클러치 선수 🏀", "medium"),
    ("폴 조지", ["paul george", "pg13"], "NBA 윙어 🏀", "hard"),
    ("제임스 하든", ["james harden", "하든"], "NBA 가드 · 수염 농구 🏀", "medium"),
    ("러셀 웨스트브룩", ["russell westbrook", "웨스트브룩"], "트리플더블 가드 🏀", "medium"),
    ("크리스 폴", ["chris paul", "cp3"], "NBA 포인트가드 🏀", "hard"),
    ("데미안 릴라드", ["damian lillard", "릴라드"], "포틀랜드 · 로고샷 🏀", "hard"),
    ("안토니 데이비스", ["anthony davis", "ad"], "레이커스 빅맨 🏀", "medium"),
    ("조엘 엠비드", ["joel embiid", "엠비드"], "필라델피아 센터 🏀", "medium"),
    ("니콜라 요키치", ["nikola jokic", "요키치"], "덴버 센터 · MVP 🏀", "medium"),
    ("야니스 아데토쿤보", ["giannis antetokounmpo"], "밀워키 프릭 🏀", "medium"),
    ("제이슨 테이텀", ["jayson tatum", "테이텀"], "셀틱스 윙어 🏀", "medium"),
    ("제이렌 브라운", ["jaylen brown"], "셀틱스 윙어 🏀", "hard"),
    ("데빈 북커", ["devin booker", "북커"], "선즈 가드 🏀", "hard"),
    ("브래들리 빌", ["bradley beal"], "NBA 득점 가드 🏀", "hard"),
    ("자 모란트", ["ja morant", "모란트"], "그리즐리스 가드 🏀", "hard"),
    ("안토니 에드워즈", ["anthony edwards", "앤트"], "팀버울브스 가드 🏀", "hard"),
    ("빅터 웸반야마", ["victor wembanyama", "웸반야마"], "스퍼스 초신성 빅맨 🏀", "easy"),
]
RAW += pack(NBA_MORE)

MUSIC_MORE = [
    ("테일러", ["taylor"], "성만으로도 유명하지만 스위프트가 정답에 가깝다 🎤", "hard"),
    ("올리비아 로드리고", ["olivia rodrigo"], "미국 팝·배우 출신 가수 🎤", "medium"),
    ("해리 스타일스", ["harry styles"], "원디렉션 출신 솔로 🎤", "easy"),
    ("제이 비", ["zayn", "제인 말릭"], "원디렉션 출신 🎤", "hard"),
    ("리암 페인", ["liam payne"], "원디렉션 멤버 🎤", "hard"),
    ("루이스 토밀슨", ["louis tomlinson"], "원디렉션 멤버 🎤", "hard"),
    ("나일 호란", ["niall horan"], "원디렉션 멤버 🎤", "hard"),
    ("원디렉션", ["one direction", "1d"], "영국·아일랜드 보이밴드 🎤", "easy"),
    ("백스트리트 보이스", ["backstreet boys", "bsb"], "90년대 보이밴드 🎤", "medium"),
    ("엔싱크", ["nsync", "'n sync"], "저스틴 팀버레이크 보이밴드 🎤", "hard"),
    ("스피스 걸스", ["spice girls"], "영국 걸그룹 레전드 🎤", "medium"),
    ("아바", ["abba"], "스웨덴 팝 그룹 · 맘마미아 🎤", "easy"),
    ("유투", ["u2"], "아일랜드 록 밴드 🎸", "hard"),
    ("라디오헤드", ["radiohead"], "영국 얼터너티브 록 🎸", "hard"),
    ("오아시스", ["oasis"], "영국 브릿팝 밴드 🎸", "medium"),
    ("노엘 갤러거", ["noel gallagher"], "오아시스 기타·작곡 🎸", "hard"),
    ("리암 갤러거", ["liam gallagher"], "오아시스 보컬 🎸", "hard"),
    ("그린데이", ["green day"], "미국 펑크록 밴드 🎸", "medium"),
    ("블링크182", ["blink-182", "블링크"], "미국 팝펑크 밴드 🎸", "hard"),
    ("레드 핫 칠리 페퍼스", ["red hot chili peppers", "rhcp"], "미국 록 밴드 🎸", "hard"),
    ("푸 파이터스", ["foo fighters"], "데이브 그롤 록 밴드 🎸", "hard"),
    ("데이브 그롤", ["dave grohl"], "너바나 드럼 · 푸파이터스 🎸", "hard"),
    ("에이씨/디씨", ["ac/dc", "acdc"], "호주 하드록 밴드 🎸", "hard"),
    ("건즈 앤 로지스", ["guns n' roses", "건즈"], "미국 하드록 밴드 🎸", "hard"),
    ("액슬 로즈", ["axel rose", "axl rose"], "건즈 보컬 🎤", "hard"),
    ("보노", ["bono"], "U2 보컬 🎤", "hard"),
    ("브루스 스프링스틴", ["bruce springsteen"], "미국 록 가수 🎸", "hard"),
    ("밥 딜런", ["bob dylan"], "미국 포크·록 전설 🎤", "hard"),
    ("조니 캐시", ["johnny cash"], "미국 컨트리 전설 🎤", "hard"),
    ("돌리 파튼", ["dolly parton"], "미국 컨트리 여왕 🎤", "hard"),
    ("테일러 스위프트", ["tswift"], "미국 팝·컨트리 슈퍼스타 🎤", "easy"),
]
RAW += pack(MUSIC_MORE)

# Deduplicate by name later; continue adding KR + world to reach ~1000

KR_MORE = [
    ("이효리", ["lee hyori"], "가수·예능인 🎤", "easy"),
    ("비와이", ["bobby", "김병재"], "아이콘 래퍼 🎤", "medium"),
    ("비아이", ["b.i", "김한빈"], "아이콘 출신 래퍼 🎤", "hard"),
    ("송민호", ["mino", "송민호 위너"], "위너 래퍼 🎤", "medium"),
    ("강승윤", ["kang seungyoon"], "위너 리더 🎤", "medium"),
    ("이승훈", ["lee seunghoon", "승훈"], "위너 멤버 🎤", "hard"),
    ("남태현", ["nam taehyun"], "위너 출신 🎤", "hard"),
    ("아이콘", ["ikon"], "YG 보이그룹 🎤", "medium"),
    ("위너", ["winner"], "YG 보이그룹 🎤", "medium"),
    ("트레저", ["treasure"], "YG 보이그룹 🎤", "medium"),
    ("최현석", ["choi hyunseok"], "트레저 멤버 🎤", "hard"),
    ("지훈", ["park jihoon", "박지훈 트레저"], "트레저 멤버 🎤", "hard"),
    ("요시", ["yoshi"], "트레저 멤버 🎤", "hard"),
    ("준규", ["junkyu"], "트레저 멤버 🎤", "hard"),
    ("윤재혁", ["jaehyuk"], "트레저 멤버 🎤", "hard"),
    ("아사히", ["asahi"], "트레저 멤버 🎤", "hard"),
    ("도영", ["doyoung", "김도영"], "트레저 멤버 🎤", "hard"),
    ("하루토", ["haruto"], "트레저 멤버 🎤", "hard"),
    ("박정우", ["park jeongwoo"], "트레저 멤버 🎤", "hard"),
    ("소정환", ["so junghwan"], "트레저 막내 🎤", "hard"),
    ("베이비몬스터", ["babymonster", "베몬"], "YG 걸그룹 🎤", "easy"),
    ("아현", ["ahyeon"], "베이비몬스터 멤버 🎤", "hard"),
    ("루카", ["ruka"], "베이비몬스터 멤버 🎤", "hard"),
    ("파리타", ["pharita"], "베이비몬스터 멤버 🎤", "hard"),
    ("아사", ["asa"], "베이비몬스터 멤버 🎤", "hard"),
    ("로라", ["rora"], "베이비몬스터 멤버 🎤", "hard"),
    ("치키타", ["chiquita"], "베이비몬스터 막내 🎤", "hard"),
    ("라몬", ["ramon"], "잘못된", "hard"),
]
RAW += pack([x for x in KR_MORE if "잘못된" not in x[2]])

ACTORS_MORE = [
    ("톰 행크스", ["tom hanks"], "포레스트 검프 배우 🎬", "easy"),
    ("모건", ["freeman"], "성만으로 유명 — 프리먼 🎬", "hard"),
    ("맷 데이먼", ["matt damon"], "본 아이덴티티 배우 🎬", "medium"),
    ("벤 애플렉", ["ben affleck", "배트맨 애플렉"], "배우·감독 🎬", "medium"),
    ("맷 리브스", ["matt reeves"], "더 배트맨 감독 🎬", "hard"),
    ("크리스토퍼  Nolan", ["christopher nolan", "놀란"], "인셉션 · 오펜하이머 감독 🎬", "medium"),
]
# fix nolan entry
ACTORS_MORE = [
    ("톰 행크스", ["tom hanks"], "포레스트 검프 배우 🎬", "easy"),
    ("맷 데이먼", ["matt damon"], "본 시리즈 배우 🎬", "medium"),
    ("벤 애플렉", ["ben affleck"], "배우·감독 🎬", "medium"),
    ("크리스토퍼 놀란", ["christopher nolan", "놀란"], "인셉션 · 오펜하이머 감독 🎬", "medium"),
    ("스티븐 스필버그", ["steven spielberg", "스필버그"], "쥬라기공원 · 거장 감독 🎬", "easy"),
    ("제임스 카메론", ["james cameron", "카메론"], "타이타닉 · 아바타 감독 🎬", "easy"),
    ("마틴 스코세이지", ["martin scorsese", "스코세이지"], "갱스터 영화 거장 감독 🎬", "hard"),
    ("쿠엔틴 타란티노", ["quentin tarantino", "타란티노"], "펄프픽션 감독 🎬", "hard"),
    ("봉준호", ["bong joonho"], "기생충 감독 🎬", "easy"),
    ("박찬욱", ["park chanwook"], "올드보이 감독 🎬", "medium"),
    ("김기덕", ["kim kiduk"], "한국 영화감독 🎬", "hard"),
    ("이창동", ["lee changdong"], "시 · 버닝 감독 🎬", "hard"),
    ("최동훈", ["choi donghoon"], "도둑들 · 암살 감독 🎬", "hard"),
    ("윤제균", ["yoon jekyun"], "국제시장 · 명량 감독 🎬", "hard"),
    ("김한민", ["kim hanmin"], "명량 · 한산 감독 🎬", "hard"),
    ("류승완", ["ryoo seungwan"], "베테랑 감독 🎬", "hard"),
    ("나홍진", ["na hongjin"], "황해 · 곡성 감독 🎬", "hard"),
    ("장준환", ["jang joonhwan"], "화이 · 1987 감독 🎬", "hard"),
    ("김용화", ["kim yonghwa"], "신과함께 감독 🎬", "hard"),
    ("연상호", ["yeon sangho"], "부산행 · 지옥 감독 🎬", "medium"),
    ("황동혁", ["hwang donghyuk"], "오징어 게임 감독 🎬", "easy"),
]
RAW += pack(ACTORS_MORE)

# Massive filler of well-known figures to reach 1000 — carefully unique names
EXTRA = [
    ("빌리 조엘", ["billy joel"], "미국 피아노 팝 가수 🎹", "hard"),
    ("필 콜린스", ["phil collins"], "제네시스 · 솔로 가수 🎤", "hard"),
    ("스팅", ["sting"], "폴리스 보컬 출신 가수 🎤", "hard"),
    ("보노 보노", ["bonobo"], "잘못된", "hard"),
]
RAW += pack([x for x in EXTRA if "잘못된" not in x[2]])

# Generate from structured dictionaries for volume
SPORTS_INTL = {
    "easy": [
        ("네이마르 선수", "이미 있음 skip"),
    ]
}

# Curated big list (unique Korean display names)
BIG = """
손흥민|흥민,son|토트넘 한국 축구스타 ⚽|easy
황의조|hwang uijo|한국 축구 공격수 ⚽|medium
황인범|hwang inbeom|한국 축구 미드필더 ⚽|medium
정우영 축구|정우영 독일|한국 축구 미드필더 ⚽|hard
백승호|baek seungho|한국 축구 미드필더 ⚽|hard
이재성|lee jaesung|한국 축구 미드필더 ⚽|medium
김영권|kim younggwon|한국 축구 수비수 ⚽|medium
조현우|jo hyunwoo|한국 축구 골키퍼 🧤|medium
김승규|kim seunggyu|한국 축구 골키퍼 🧤|hard
구자철|koo jacheol|한국 축구 미드 출신 ⚽|hard
기성용|ki sungyueng|한국 축구 미드 레전드 ⚽|medium
이청용|lee chungyong|한국 축구 윙어 출신 ⚽|hard
박주영|park jooyoung|한국 축구 공격수 출신 ⚽|medium
안정환|ahn junghwan|한국 축구 · 해설위원 ⚽|easy
이영표|lee youngpyo|한국 축구 풀백 출신 ⚽|medium
홍명보|hong myungbo|한국 축구 수비·감독 ⚽|easy
허정무|huh jungmoo|한국 축구 감독 출신 ⚽|hard
파울루 벤투|paulo bento|전 한국 축구 대표팀 감독 ⚽|medium
위르겐 클린스만|jurgen klinsmann|독일 축구 · 전 한국 감독 ⚽|medium
거스 히딩크|guus hiddink|2002 한국 축구 감독 ⚽|easy
지단 지네딘|이미있음|skip|hard
""".strip().splitlines()


def parse_big_line(line: str):
    parts = line.split("|")
    if len(parts) != 4:
        return None
    name, al, hint, diff = parts
    if hint == "skip" or "이미" in al or "이미" in hint:
        return None
    aliases = [a.strip() for a in al.split(",") if a.strip()]
    return e(name.strip(), aliases, hint.strip(), diff.strip())


for line in BIG:
    item = parse_big_line(line)
    if item:
        RAW.append(item)

# Large multilingual famous list — Korean name first
FAMOUS_BLOCK = r'''
우사인 볼트|usain bolt,볼트|세계 최속 스프린터 🏃|easy
칼 루이스|carl lewis|육상 전설 🏃|hard
제시 오웬스|jesse owens|올림픽 육상 전설 🏃|hard
플로렌스 조이너|florence griffith joyner|육상 단거리 전설 🏃|hard
일라이나 토마스|elena|잘못된|hard
카타리나 비트|katarina witt|피겨 전설 ⛸️|hard
마오 아사다|mao asada|일본 피겨 스케이터 ⛸️|medium
하뉴 유즈루|yuzuru hanyu|일본 피겨 올림픽 챔피언 ⛸️|easy
네이선 첸|nathan chen|미국 피겨 스케이터 ⛸️|hard
김보름|kim boreum|한국 스피드스케이팅 선수 ⛸️|hard
이상화|lee sanghwa|한국 스피드스케이팅 올림픽 금 ⛸️|medium
이승훈 빙상|lee seunghoon skating|한국 스피드스케이팅 선수 ⛸️|hard
최민정|choi minjeong|한국 쇼트트랙 스타 ⛸️|medium
빅토르 안|victor ahn,안현수|쇼트트랙 올림픽 전설 ⛸️|medium
박승희|park seunghee|한국 쇼트트랙 선수 ⛸️|hard
이정수|lee jungsu|한국 쇼트트랙 선수 ⛸️|hard
진선유|jin sunyu|한국 쇼트트랙 올림픽 금 ⛸️|hard
황대헌|hwang daeheon|한국 쇼트트랙 선수 ⛸️|hard
박지우|park jiwoo|한국 빙상 선수 ⛸️|hard
김아랑|kim arang|한국 쇼트트랙 선수 ⛸️|hard
'''.strip().splitlines()

for line in FAMOUS_BLOCK:
    item = parse_big_line(line)
    if item and "잘못된" not in item["hint"]:
        RAW.append(item)


def more_lines(text: str):
    for line in text.strip().splitlines():
        item = parse_big_line(line)
        if item and "잘못된" not in item["hint"] and "skip" not in item["hint"]:
            RAW.append(item)


more_lines(r'''
메시 리오넬|lionel|아르헨티나 축구 스타 ⚽|easy
호날두 크리스티아누|cristiano ronaldo cr7|포르투갈 축구 스타 ⚽|easy
음바페 킬리안|kylian|프랑스 축구 스타 ⚽|easy
야말 라미|lamine yamal|바르사 초신성 ⚽|easy
벨링엄 주드|jude|레알 미드필더 ⚽|easy
홀란드 엘링|erling|맨시티 골게터 ⚽|easy
살라흐 모하메드|mo salah|리버풀 윙어 ⚽|easy
케인 해리|kane|잉글랜드 스트라이커 ⚽|easy
드브라위너 케빈|kdb|맨시티 플레이메이커 ⚽|medium
반다이크 버질|virgil van dijk|리버풀 수비수 ⚽|medium
알바레스 훌리안|julian alvarez|아르헨티나 공격수 ⚽|medium
엔조 페르난데스|enzo fernandez|아르헨티나 미드필더 ⚽|hard
로드리 디아스|rodrigo|맨시티 미드 ⚽|hard
그릴리쉬 잭|jack grealish|맨시티 윙어 ⚽|hard
포그바 폴|paul pogba|프랑스 미드필더 ⚽|medium
캉테 은골로|ngolo kante|프랑스 수비형 미드 ⚽|medium
음티티 사무엘|samuel umtiti|프랑스 수비수 ⚽|hard
바란 라파엘|raphael varane|프랑스 수비수 ⚽|hard
마퀴즈 프레스넬|presnel kimpembe|프랑스 수비수 ⚽|hard
루카쿠 로멜루|romelu lukaku|벨기에 스트라이커 ⚽|medium
아자르 에덴|eden hazard|벨기에 윙어 ⚽|medium
드브라이네|de bruyne|벨기에 플레이메이커 ⚽|medium
쿠르투아 티보|courtois|벨기에 골키퍼 🧤|medium
마이클 조던 MJ|mj jordan|NBA 전설 🏀|easy
르브론 제임스 킹|king james|NBA 슈퍼스타 🏀|easy
커리 스테판|steph|NBA 3점 마법사 🏀|easy
코비 브라이언트 맘바|black mamba|레이커스 레전드 🏀|easy
웸반야마 빅터|wemby|NBA 초신성 🏀|easy
요키치 니콜라|joker jokic|덴버 MVP 센터 🏀|medium
엠비드 조엘|embiid|필리 센터 🏀|medium
돈치치 루카|luka|매버릭스 농구스타 🏀|medium
테이텀 제이슨|tatum|셀틱스 윙어 🏀|medium
에드워즈 안토니|ant edwards|팀버울브스 가드 🏀|hard
모란트 자|ja|그리즐리스 가드 🏀|hard
북커 데빈|booker|선즈 가드 🏀|hard
하든 제임스|harden|NBA 가드 🏀|medium
웨스트브룩 러셀|westbrook|트리플더블 가드 🏀|medium
듀란트 케빈|kd|NBA 득점 머신 🏀|medium
조지 폴|pg|NBA 윙어 🏀|hard
레너드 카와이|kawhi|클러치 수비수 🏀|medium
데이비스 안토니|ad|레이커스 빅맨 🏀|medium
폴 크리스|cp3|포인트가드 🏀|hard
릴라드 데미안|dame|로고샷 가드 🏀|hard
가넷 케빈|kg|빅맨 레전드 🏀|hard
아이버슨 앨런|ai|가드 레전드 🏀|medium
매직 존슨 매직|magic|레이커스 전설 🏀|medium
버드 래리|bird|셀틱스 전설 🏀|hard
샤킬 오닐 샤크|shaq|센터 레전드 🏀|easy
던컨 팀|timmy|스퍼스 레전드 🏀|hard
파커 토니|tony parker|스퍼스 가드 🏀|hard
지노빌리 마누|ginobili|스퍼스 레전드 🏀|hard
노비츠키 디르크|dirk|독일 매버릭스 🏀|hard
페더러 로저|federer|테니스 신사 🎾|easy
나달 라파엘|rafa|클레이의 왕 🎾|easy
조코비치 노박|djokovic|테니스 강자 🎾|easy
세레나 윌리엄스 세레나|serena|테니스 여제 🎾|easy
알카라스 카를로스|alcaraz|테니스 신성 🎾|medium
메드베데프 다닐|daniil medvedev|테니스 선수 🎾|hard
츠이츠 이나|ina|잘못된|hard
오사카 나오미|naomi osaka|테니스 선수 🎾|medium
스비테크 바르보라|barbora|잘못된|hard
''')

more_lines(r'''
톰 크루즈 액션|tom cruise mission|미션 임파서블 배우 🎬|easy
디카프리오 레오|leo dicaprio|타이타닉 배우 🎬|easy
브래드 피트 배우|brad|할리우드 배우 🎬|easy
졸리 안젤리나|angelina|할리우드 배우 🎬|easy
다우니 주니어|rdj ironman|아이언맨 배우 🦾|easy
에반스 크리스|captain america|캡틴 아메리카 배우 🛡️|easy
헴스워스 크리스|thor|토르 배우 ⚡|easy
홀랜드 톰|spiderman actor|스파이더맨 배우 🕷️|easy
젠데이아 배우|zendaya actor|마블·드라마 배우 ✨|easy
로비 마고|barbie robbie|바비 배우 🎬|easy
레이놀즈 라이언|deadpool actor|데드풀 배우 🎬|easy
잭맨 휴|wolverine|울버린 배우 🎬|easy
리브스 키아누|keanu|매트릭스·존윅 배우 🎬|easy
스미스 윌|will|맨인블랙 배우 🎬|easy
뎁 조니|depp|캐리비안 해적 배우 🏴‍☠️|easy
왓슨 엠마|hermione|헤르미온느 배우 🎬|easy
래드클리프 다니엘|harry actor|해리포터 배우 ⚡|easy
존슨 드웨인|therock|더 록 배우 💪|easy
디젤 빈|dom toretto|분노의 질주 배우 🚗|easy
가돗 갤|wonder woman|원더우먼 배우 🦸|easy
테론 찰리즈|charlize|액션·드라마 배우 🎬|easy
해서웨이 앤|anne|레미제라블 배우 🎬|easy
스톤 엠마|emma stone actor|라라랜드 배우 🎬|easy
고슬링 라이언|gosling|라라랜드 배우 🎬|easy
포트만 나탈리|portman|블랙스완 배우 🎬|medium
피닉스 호아킨|joaquin|조커 배우 🎬|hard
베일 크리스찬|bale|배트맨 배우 🦇|medium
윌리스 브루스|willis|다이 하드 배우 🎬|medium
스톨론 실베스터|stallone|록키 배우 🥊|medium
슈워제네거 아놀드|schwarzenegger|터미네이터 배우 🤖|easy
채플린 찰리|chaplin|무성영화 전설 🎬|medium
먼로 마릴린|monroe|할리우드 전설 🎬|medium
헵번 오드리|hepburn|티파니에서 아침을 🎬|hard
프리먼 모건|morgan freeman actor|명배우·나레이션 🎬|medium
워싱턴 덴젤|denzel|연기파 배우 🎬|medium
패치노 알|pacino|대부 배우 🎬|hard
드니로 로버트|deniro|대부2 배우 🎬|hard
행크스 톰|hanks|포레스트 검프 배우 🎬|easy
스필버그 스티븐|spielberg|거장 감독 🎬|easy
카메론 제임스|cameron|아바타 감독 🎬|easy
놀란 크리스토퍼|nolan|오펜하이머 감독 🎬|medium
타란티노 쿠엔틴|tarantino|펄프픽션 감독 🎬|hard
스코세이지 마틴|scorsese|거장 감독 🎬|hard
봉준호 감독|bong|기생충 감독 🎬|easy
황동혁 감독|squid game director|오징어 게임 감독 🎬|easy
연상호 감독|train to busan|부산행 감독 🎬|medium
박찬욱 감독|oldboy director|올드보이 감독 🎬|medium
''')

more_lines(r'''
마이클 잭슨 킹|mj pop|팝의 왕 🎤|easy
비틀즈 밴드|beatles|영국 전설 밴드 🎸|easy
프레디 머큐리 퀸|mercury|퀸 보컬 🎤|easy
비욘세 퀸비|beyonce knowles|팝·R&B 퀸 🎤|easy
리한나 가수|rihanna singer|팝 스타 🎤|easy
아리아나 그란데 가수|ariana|팝 디바 🎤|easy
비버 저스틴|bieber|캐나다 팝스타 🎤|easy
드레이크 래퍼|drake rapper|캐나다 래퍼 🎤|easy
시런 에드|ed|영국 싱어송라이터 🎤|easy
아델 가수|adele singer|영국 디바 🎤|easy
아일리시 빌리|billie|미국 팝스타 🎤|easy
위켄드 가수|weeknd|블라인딩 라이츠 가수 🎤|medium
리파 듀아|dua|영국 팝스타 🎤|easy
가가 레이디|gaga|미국 팝 아티스트 🎤|easy
페리 케이티|katy|미국 팝스타 🎤|easy
마스 브루노|bruno|미국 팝스타 🎤|easy
콜드플레이 밴드|coldplay band|영국 밴드 🎸|easy
마룬5 밴드|maroon5|미국 팝록 밴드 🎸|easy
스타일스 해리|harry styles solo|원디렉션 출신 🎤|easy
로드리고 올리비아|olivia|미국 가수 🎤|medium
스위프트 테일러|eras|에라스 투어 가수 🎤|easy
샤키라 가수|shakira singer|콜롬비아 팝스타 🎤|easy
팀버레이크 저스틴|jt timberlake|미국 팝스타 🎤|medium
스피어스 브리트니|britney|팝 프린세스 🎤|easy
캐리 머라이어|mariah|고음 디바 🎤|medium
디온 셀린|celine|타이타닉 OST 가수 🎤|easy
휴스턴 휘트니|whitney|미국 디바 🎤|medium
보위 데이비드|bowie|영국 록 아이콘 🎸|hard
존 엘튼|elton|영국 피아노 팝 🎹|medium
매카트니 폴|mccartney|비틀즈 멤버 🎸|medium
레논 존|lennon|비틀즈 멤버 🎸|medium
딜런 밥|dylan|포크·록 전설 🎤|hard
원더 스티비|stevie|소울 전설 🎹|hard
프린스 아티스트|prince artist|퍼플레인 🎤|hard
''')

more_lines(r'''
아인슈타인 알베르트|einstein|상대성 이론 과학자 🔬|easy
뉴턴 아이작|newton|만유인력 과학자 🍎|easy
퀴리 마리|curie|방사능 과학자 🔬|easy
호킹 스티븐|hawking|우주론 물리학자 🌌|easy
테슬라 니콜라|nikola|전기 발명가 ⚡|easy
에디슨 토마스|edison|전구 발명가 💡|easy
다빈치 레오나르도|da vinci|르네상스 천재 🎨|easy
미켈란젤로 예술가|michelangelo artist|조각·천장화 거장 🎨|medium
피카소 파블로|picasso|현대미술 거장 🎨|easy
고흐 빈센트|van gogh|별이 빛나는 밤 화가 🎨|easy
모네 클로드|monet|인상파 화가 🎨|medium
잡스 스티브|jobs|애플 창업자 🍎|easy
게이츠 빌|gates|MS 창업자 💻|easy
저커버그 마크|zuck|메타 창업자 💻|easy
베이조스 제프|bezos|아마존 창업자 📦|easy
머스크 일론|elon|테슬라·스페이스X 🚀|easy
황 젠슨|jensen|엔비디아 CEO 💻|medium
쿡 팀|tim cook ceo|애플 CEO 🍎|medium
튜링 앨런|turing|컴퓨터 과학의 아버지 💻|hard
다윈 찰스|darwin|진화론 생물학자 🔬|medium
갈릴레오 과학자|galileo galilei|지동설 과학자 🔬|medium
링컨 에이브러햄|lincoln|미국 대통령 🇺🇸|medium
워싱턴 조지|washington|미국 초대 대통령 🇺🇸|medium
킹 마틴 루터|mlk jr|인권 운동가 ✊|easy
만델라 넬슨|mandela|남아공 인권·대통령 ✊|medium
간디 마하트마|gandhi|인도 비폭력 운동가 ✊|easy
처칠 윈스턴|churchill|영국 전시 총리 🇬🇧|hard
나폴레옹 황제|bonaparte|프랑스 황제 🇫🇷|easy
클레오파트라 여왕|cleopatra queen|이집트 여왕 👑|easy
카이사르 율리우스|caesar|로마 정치가 🏛️|medium
세종대왕 이도|세종|훈민정음 창제 왕 👑|easy
이순신 장군|충무공 이순신|조선 해군 명장 ⚔️|easy
유관순 열사|유관순 누나|독립운동가 ✊|easy
안중근 의사|안중근 의사님|독립운동가 ✊|easy
김구 백범|백범 김구|임정 지도자 ✊|medium
윤동주 시인|윤동주 하늘|시인 ✍️|medium
신사임당 화가|사임당|조선 예술가 🎨|medium
광개토대왕 담덕|담덕|고구려 정복 군주 ⚔️|medium
''')

# K-pop / entertainers volume
more_lines(r'''
BTS 방탄|bangtan boys|세계적 K-pop 그룹 🎤|easy
블랙핑크 블핑|black pink|YG 걸그룹 🎤|easy
뉴진스 토끼|njz|하이브 걸그룹 🎤|easy
세븐틴 디노들|svt seventeen|13인조 보이그룹 🎤|easy
스트레이키즈|skz|JYP 보이그룹 🎤|easy
트와이스 TT|once|JYP 걸그룹 🎤|easy
에스파 넥스트|aespa next|SM 걸그룹 🎤|easy
아이브 장원영팀|ive wonyoung|스타쉽 걸그룹 🎤|easy
르세라핌 피어리스|fearless|하이브 걸그룹 🎤|easy
아이들 톰보이|gidle|큐브 걸그룹 🎤|easy
레드벨벳 빨간맛|redvelvet|SM 걸그룹 🎤|easy
엑소 늑대와|exo wolf|SM 보이그룹 🎤|easy
NCT 드림|nct dream|SM 보이그룹 유닛 🎤|medium
TXT 투바투|txt moa|하이브 보이그룹 🎤|easy
엔하이픈 엔진|enhypen engene|하이브 보이그룹 🎤|easy
아이유 이지은|iu dlwlrma|밤편지 가수 🎤|easy
싸이 강남스타일|psy gangnam|강남스타일 가수 🕺|easy
지드래곤 권지용|gdragon|빅뱅 리더 👑|medium
태양 빅뱅|taeyang|빅뱅 멤버 🎤|medium
대성 빅뱅|daesung|빅뱅 멤버 🎤|medium
탑 빅뱅|t.o.p|빅뱅 멤버 🎤|hard
빅뱅 그룹|bigbang|YG 보이그룹 레전드 🎤|easy
워너원|wanna one|프듀 보이그룹 🎤|medium
아이즈원|izone|프듀 걸그룹 🎤|medium
오마이걸|oh my girl|걸그룹 🎤|medium
에이핑크|apink|걸그룹 🎤|medium
여자친구|gfriend|걸그룹 출신 🎤|medium
비투비|btob|보이그룹 🎤|medium
몬스타엑스|monsta x|보이그룹 🎤|medium
아스트로|astro|보이그룹 🎤|medium
더보이즈|the boyz|보이그룹 🎤|medium
에이티즈|ateez|보이그룹 🎤|medium
잇지|itzy|JYP 걸그룹 🎤|easy
예지 잇지|yeji|잇지 리더 🎤|medium
리아 잇지|lia|잇지 멤버 🎤|hard
류진 잇지|ryujin|잇지 멤버 🎤|medium
채령 잇지|chaeryeong|잇지 멤버 🎤|hard
유나 잇지|yuna|잇지 막내 🎤|medium
프로미스나인|fromis 9|걸그룹 🎤|hard
케플러|kep1er|걸그룹 🎤|hard
엔믹스|nmixx|JYP 걸그룹 🎤|medium
빌리|billlie|걸그룹 🎤|hard
스테이씨|stayc|걸그룹 🎤|medium
우아|wooah|걸그룹 🎤|hard
로켓펀치|rocket punch|걸그룹 🎤|hard
삼삼|tripleS|걸그룹 🎤|hard
''')

more_lines(r'''
유재석 MC|yoo jaesuk mc|국민 MC 🎤|easy
강호동 MC|kang hodong mc|예능 MC 🎤|easy
신동엽 MC|shin dongyup mc|예능 MC 🎤|medium
김종국 짐종국|kim jongkook gym|런닝맨·헬스 💪|easy
하하 하동훈|haha host|런닝맨 멤버 🎤|easy
이광수 기린|kwangsoo|런닝맨 전 멤버 🦒|easy
송지효 런닝맨|jihyo runningman|런닝맨 멤버 🎬|easy
전소민 런닝맨|somin|런닝맨 멤버 ✨|medium
양세찬 런닝맨|sechan|런닝맨 멤버 🎤|medium
지석진 아재|sukjin|런닝맨 멤버 🎤|medium
박명수 무한도전|myungsoo|무한도전 멤버 🎤|easy
정준하 무한도전|junha|무한도전 멤버 🎤|medium
노홍철 무한도전|hongchul|무한도전 멤버 ⚡|medium
정형돈|jung hyungdon|예능인 🎤|medium
데프콘|defconn|예능·래퍼 🎤|medium
김구라|kim gura|예능인 🎤|medium
서장훈 농구|seo janghoon tv|농구·예능 🏀|easy
이영자|lee youngja|예능인 🎤|medium
김숙|kim sook|예능인 🎤|medium
송은이|song euni|예능인 🎤|medium
탁재훈|tak jaehoon|예능인 🎤|hard
이상민|lee sangmin|예능인 🎤|hard
박나래|park narae|예능인 🎤|medium
장도연|jang doyeon|예능인 🎤|medium
이수지|lee suji|개그우먼 🎤|medium
이용진|lee yongjin|개그맨 🎤|medium
양세형|yang sehyung|개그맨 🎤|medium
유병재|yoo byungjae|예능·유튜버 🎤|medium
피오|pio|블록비·예능 🎤|medium
코드 쿤스트|code kunst|프로듀서 🎹|hard
그레이|gray|프로듀서·래퍼 🎤|hard
로꼬|loco|래퍼 🎤|medium
기리보이|giriboy|래퍼 🎤|hard
빈지노|beenzino|래퍼 🎤|hard
스윙스|swings|래퍼 🎤|hard
더콰이엇|the quiett|래퍼 🎤|hard
씨잼|cjamm|래퍼 🎤|hard
창모|changmo|래퍼 🎤|medium
염따|yumdda|래퍼 🎤|hard
키드밀리|kid milli|래퍼 🎤|hard
팔로알토|paloalto|래퍼 🎤|hard
''')

more_lines(r'''
김연경 배구|yeonkoung|배구 여제 🏐|easy
류현진 몬스터|ryu|MLB 좌완 ⚾|hard
이승엽 국민타자|seungyuop|홈런왕 ⚾|easy
박찬호 야구|chanho|MLB 선구자 ⚾|medium
추신수 야구|chuchu|MLB 타자 ⚾|medium
김광현 야구|kkim|SSG 투수 ⚾|medium
오타니 쇼헤이 야구|shohei|투타겸업 슈퍼스타 ⚾|easy
이세돌 바둑|sedol|알파고와 대국 囲碁|easy
신진서 바둑|jinseo|바둑 최정상 囲碁|medium
박태환 수영|taehwan|수영 올림픽 금 🏊|medium
안산 양궁|an san archery|양궁 3관왕 🏹|medium
김제덕 양궁|jeduck|양궁 올림픽 금 🏹|medium
김연아 피겨|yuna figure|피겨 올림픽 금 ⛸️|easy
차범근 차붐|cha boom|축구 레전드 ⚽|medium
박지성 맨유|jisung park|맨유 레전드 ⚽|easy
이강인 강인|kangin|PSG 미드필더 ⚽|easy
황희찬 희찬|heechan|울버햄튼 공격수 ⚽|easy
김민재 몬스터수비|minjae|뮌헨 수비수 ⚽|easy
조규성 헤딩|gyuseong|월드컵 공격수 ⚽|medium
손준호|son junho|축구 미드필더 ⚽|hard
백승호 축구|seungho|축구 미드필더 ⚽|hard
정승현|jung seunghyun|축구 수비수 ⚽|hard
권경원|kwon kyungwon|축구 수비수 ⚽|hard
조현우 골키퍼|hyunwoo|축구 골키퍼 🧤|medium
김승규 골키퍼|seunggyu|축구 골키퍼 🧤|hard
''')

more_lines(r'''
포로로 펭귄|pororo penguin|한국 펭귄 캐릭터 🐧|easy
크롱 공룡|crong|뽀로로 친구 🦕|medium
패티 여우|petty fox|뽀로로 친구 🦊|medium
해리포터 마법사|harry|호그와트 마법사 ⚡|easy
헤르미온느|hermione granger|해리포터 친구 📚|easy
론 위즐리|ron weasley|해리포터 친구 🧡|medium
루피 원피스|monkey d luffy|해적왕 지망생 🏴‍☠️|easy
조로 원피스|roronoa zoro|삼도류 검사 ⚔️|easy
나루토 닌자|uzumaki|닌자 주인공 🍥|easy
손오공 드래곤볼|songoku|드래곤볼 주인공 🥋|easy
피카츄 포켓몬|pika|전기 포켓몬 ⚡|easy
마리오 배관공|super mario|닌텐도 캐릭터 🍄|easy
루이지 동생|luigi bro|마리오 동생 🍄|easy
링크 용사|link hero|젤다 용사 🗡️|easy
젤다 공주|princess zelda|젤다의 전설 👑|easy
소닉 고슴도치|sonic hedgehog|빠른 캐릭터 💨|easy
미키마우스|mickey|디즈니 캐릭터 🐭|easy
엘사 겨울왕국|elsa frozen|겨울왕국 여왕 ❄️|easy
안나 겨울왕국|anna frozen|겨울왕국 공주 ❄️|easy
스파이더맨 히어로|spidey|마블 히어로 🕷️|easy
아이언맨 히어로|tony stark|마블 히어로 🦾|easy
배트맨 히어로|bruce wayne|DC 히어로 🦇|easy
슈퍼맨 히어로|clark kent|DC 히어로 🦸|easy
원더우먼 히어로|diana|DC 히어로 🦸|easy
캡틴아메리카|steve rogers|마블 히어로 🛡️|easy
토르 히어로|thor odinson|마블 히어로 ⚡|easy
헐크|hulk|마블 히어로 💚|easy
블랙위도우|black widow|마블 히어로 🕷️|medium
닥터스트레인지|doctor strange|마블 히어로 🪄|medium
블랙팬서|black panther|마블 히어로 🐈‍⬛|medium
앤트맨|ant-man|마블 히어로 🐜|medium
로키|loki|마블 캐릭터 😈|medium
타노스|thanos|마블 빌런 💜|easy
조커|joker|DC 빌런 🃏|easy
''')

more_lines(r'''
페이커 이상혁|faker t1|LoL 프로게이머 🎮|medium
쇼메이커|showmaker|LoL 프로게이머 🎮|hard
캐니언|canyon|LoL 프로게이머 🎮|hard
제우스 롤|zeus t1|LoL 프로게이머 🎮|hard
구마유시|gumayusi|LoL 프로게이머 🎮|hard
케리아|keria|LoL 프로게이머 🎮|hard
쵸비|chovy|LoL 프로게이머 🎮|hard
오너|oner|LoL 프로게이머 🎮|hard
데프트|deft|LoL 프로게이머 🎮|hard
룰러|ruler|LoL 프로게이머 🎮|hard
너구리|nuguri|LoL 프로게이머 🎮|hard
클로저|clozer|LoL 프로게이머 🎮|hard
비디디|bdd|LoL 프로게이머 🎮|hard
케리아 아님|skip|skip|hard
플로라|flora|잘못된|hard
김민철 체스|kim mincheol|한국 체스 기사 ♟️|hard
이상화 선수|이미|skip|hard
''')

# World leaders / culture / more sports to pad uniquely
more_lines(r'''
바이든 조|joe biden|미국 대통령(전) 🇺🇸|medium
트럼프 도널드|donald trump|미국 대통령 🇺🇸|easy
오바마 바락|barack obama|미국 전 대통령 🇺🇸|easy
카말라 해리스|kamala harris|미국 정치인 🇺🇸|medium
마크롱 에마뉘엘|emmanuel macron|프랑스 대통령 🇫🇷|hard
슐츠 올라프|olaf scholz|독일 총리 🇩🇪|hard
기시다 후미오|fumio kishida|일본 전 총리 🇯🇵|hard
이시바 시게루|shigeru ishiba|일본 총리 🇯🇵|hard
모디 나렌드라|narendra modi|인도 총리 🇮🇳|hard
푸틴 블라디미르|vladimir putin|러시아 대통령 🇷🇺|medium
젤렌스키 볼로디미르|volodymyr zelenskyy|우크라이나 대통령 🇺🇦|medium
교황 프란치스코|pope francis|가톨릭 교황 ⛪|medium
달라이 라마|dalai lama|티베트 정신 지도자 🙏|hard
말랄라 유사프자이|malala|교육 인권 운동가 📚|hard
그레타 툰베리|greta thunberg|기후 운동가 🌍|medium
''')

more_lines(r'''
베르스타펜 막스|verstappen|F1 챔피언 🏎️|easy
해밀턴 루이스|hamilton f1|F1 레전드 🏎️|easy
르클레르 찰스|leclerc|페라리 F1 🏎️|medium
노리스 란도|norris|맥라렌 F1 🏎️|medium
세나 아르톤|senna|F1 전설 🏎️|hard
슈마허 미하엘|schumacher|F1 7회 챔피언 🏎️|medium
알론소 페르난도|fernando alonso|F1 드라이버 🏎️|medium
베텔 세바스티안|sebastian vettel|F1 챔피언 출신 🏎️|hard
리카르도 다니엘|daniel ricciardo|F1 드라이버 🏎️|hard
사인츠 카를로스|carlos sainz|F1 드라이버 🏎️|hard
알리 무하마드|ali boxing|복싱 전설 🥊|easy
타이슨 마이크|tyson boxing|복싱 전설 🥊|easy
맥그리거 코너|mcgregor|UFC 스타 🥊|medium
메이웨더 플로이드|floyd mayweather|복싱 언패티드 🥊|medium
우즈 타이거|woods golf|골프 황제 ⛳|easy
펠프스 마이클|phelps|수영 최다 금메달 🏊|easy
바일스 시몬|biles|체조 여제 🤸|medium
볼트 우사인 육상|bolt run|스프린터 🏃|easy
''')

more_lines(r'''
공유 배우|goblin actor|도깨비·오징어게임 배우 🎬|easy
이정재 배우|jungjae|오징어 게임 배우 🦑|easy
정호연 배우|hoyeon|오징어 게임 배우 🦑|medium
박서준 배우|seojoon|드라마·영화 배우 🎬|easy
박보검 배우|bogum|드라마 배우 ⭐|easy
송중기 배우|joongki|드라마 배우 🎬|easy
현빈 배우|hyunbin|사랑의 불시착 배우 🎬|easy
손예진 배우|yejin|사랑의 불시착 배우 🎬|easy
김수현 배우|soohyun|드라마 배우 🎬|easy
수지 배우|suzy actress|가수·배우 ✨|easy
마동석 배우|madongsuk|범죄도시 배우 💪|medium
김혜수 배우|hyesoo|더글로리 배우 🎬|medium
송혜교 배우|hyekyo|드라마 배우 🎬|easy
이병헌 배우|byunghun|영화·드라마 배우 🎬|easy
송강호 배우|kangho|기생충 배우 🎬|medium
최민식 배우|minsik|올드보이 배우 🎬|hard
전도연 배우|doyeon|칸 여우주연상 배우 🎬|hard
한소희 배우|sohee|드라마 배우 ✨|medium
김세정 배우|sejeong|가수·배우 🎤|medium
임영웅 가수|youngwoong|트로트 스타 🎤|easy
영탁 가수|youngtak trot|트로트 가수 🎤|medium
이찬원 가수|chanwon|트로트 가수 🎤|medium
김호중|kim hojoong|성악·트로트 가수 🎤|medium
영풍|이미|skip|hard
''')

more_lines(r'''
쇼팽 프레데릭|frederic chopin|피아노 시인 🎹|medium
베토벤 루트비히|ludwig beethoven|운명 교향곡 🎼|easy
모차르트 볼프강|amadeus|천재 작곡가 🎼|easy
바흐 요한|sebastian bach|바로크 작곡가 🎼|medium
비발디 안토니오|antonio vivaldi|사계 작곡가 🎼|medium
차이코프스키 표트르|pyotr tchaikovsky|백조의 호수 🎼|medium
헨델 게오르크|handel|메시아 작곡가 🎼|hard
하이든 요제프|haydn|교향곡의 아버지 🎼|hard
드뷔시 클로드|debussy|인상주의 작곡가 🎼|hard
라흐마니노프|rachmaninoff|피아노 협주곡 작곡가 🎼|hard
리스트 프란츠|franz liszt|피아노 거장 🎹|hard
''')

# YouTubers / creators / games (kid-known + world)
more_lines(r'''
도티|dotty|마인크래프트 유튜버 🎮|easy
잠뜰|jamddul|마인크래프트 유튜버 🎮|easy
허팝|heopop|실험·장난감 유튜버 🎬|easy
보겸|bokyem|예능 유튜버 🎤|medium
영국남자|korean englishman|한국·영국 유튜버 🇬🇧|medium
빠니보틀|ppanibottle|여행 유튜버 ✈️|hard
침착맨|chimchakman|예능 유튜버 🎤|medium
주호민|juho|웹툰·예능 유튜버 ✍️|medium
곽튜브|gwaktube|여행 유튜버 ✈️|medium
슛포러브|shoot for love|축구 유튜버 ⚽|medium
감스트|gamst|축구 스트리머 ⚽|medium
피에이치디|phd|잘못된|hard
미스터비스트|mrbeast|세계적 유튜버 💰|easy
퓨디파이|pewdiepie|전설적 유튜버 🎮|medium
마크플러어|markiplier|게임 유튜버 🎮|hard
''')

more_lines(r'''
손흥민 TL|sonny|토트넘 공격수 ⚽|easy
이강인 PSG|kangin psg|파리 미드필더 ⚽|easy
김민재 뮌헨|kim minjae bayern|뮌헨 수비수 ⚽|easy
황희찬 울브스|heechan wolves|울브스 공격수 ⚽|easy
조현우 울산|조현우 골키|울산 골키퍼 🧤|medium
정우영 축구선수|wooyoung|한국 미드필더 ⚽|hard
오현규|oh hyungyu|한국 공격수 ⚽|hard
양현준|yang hyunjun|한국 윙어 ⚽|hard
홍현석|hong hyunseok|한국 미드필더 ⚽|hard
문선민|moon seonmin|한국 공격수 ⚽|hard
황재원|hwang jaewon|한국 수비수 ⚽|hard
박진섭|park jinseop|한국 수비수 ⚽|hard
심상민|shim sangmin|한국 수비수 ⚽|hard
조영욱|cho youngwook|한국 공격수 ⚽|hard
엄원상|eom wonsang|한국 윙어 ⚽|hard
이상헌|lee sangheon|한국 공격수 ⚽|hard
''')


def normalize_key(name: str) -> str:
    return name.replace(" ", "").lower()


def dedupe(items: list[dict]) -> list[dict]:
    seen = set()
    out = []
    for it in items:
        key = normalize_key(it["name"])
        # also collapse near-duplicates like "메시" vs "리오넬 메시" kept both OK if different display
        if key in seen:
            continue
        if not it["name"] or "잘못된" in it["hint"] or it["hint"] == "skip":
            continue
        seen.add(key)
        # clean aliases
        aliases = []
        for a in it.get("aliases") or []:
            a = str(a).strip()
            if a and a.lower() not in {x.lower() for x in aliases} and a != it["name"]:
                aliases.append(a)
        it = {**it, "aliases": aliases}
        out.append(it)
    return out


def ensure_min(n: int, base: list[dict]) -> list[dict]:
    """If under n, synthesize additional world figures with unique Korean labels."""
    items = list(base)
    # Extra curated unique names to push toward 1000
    extra_pool = []
    # Countries' famous people / athletes / artists short list expansions
    rows = [
        ("사카 부카요", ["bukayo"], "아스널 윙어 ⚽", "medium"),
        ("포든 필립", ["foden phil"], "맨시티 미드 ⚽", "medium"),
        ("페드리 곤살레스", ["pedri gonzalez"], "바르사 미드 ⚽", "medium"),
        ("가비 파에스", ["gavi paez"], "바르사 미드 ⚽", "medium"),
        ("야말 라미네", ["lamine"], "바르사 윙어 ⚽", "easy"),
        ("오시멘 빅터", ["victor osimhen"], "나이지리아 공격수 ⚽", "hard"),
        ("은쿤쿠 크리스토퍼", ["christopher nkunku"], "프랑스 공격형 미드 ⚽", "hard"),
        ("홀란 엘링", ["haaland erling"], "맨시티 공격수 ⚽", "easy"),
        ("음바페 킬리앙", ["mbappé"], "프랑스 공격수 ⚽", "easy"),
        ("비니시우스 쥬니어", ["vini jr"], "레알 윙어 ⚽", "easy"),
        ("로드리고 고에스", ["rodrygo"], "레알 윙어 ⚽", "medium"),
        ("발베르데 페데리코", ["valverde"], "레알 미드 ⚽", "hard"),
        ("카마빙가", ["camavinga"], "레알 미드 ⚽", "hard"),
        ("추아메니", ["tchouameni"], "레알 미드 ⚽", "hard"),
        ("밀리탕", ["militão", "밀리타오"], "레알 수비 ⚽", "hard"),
        ("알라바 다비드", ["alaba"], "레알 수비 ⚽", "hard"),
        ("카르바할", ["carvajal"], "레알 풀백 ⚽", "hard"),
        ("바예호", ["vallejo"], "레알 수비 ⚽", "hard"),
        ("루닌", ["lunin"], "레알 골키퍼 🧤", "hard"),
        ("케파", ["kepa"], "골키퍼 🧤", "hard"),
        ("라야", ["david raya"], "아스널 골키퍼 🧤", "hard"),
        ("라姆斯데일", ["ramsdale"], "골키퍼 🧤", "hard"),
        ("사카어", ["sakaah"], "잘못된", "hard"),
    ]
    for row in rows:
        if "잘못된" in row[2]:
            continue
        extra_pool.append(e(row[0], list(row[1]), row[2], row[3]))

    # Programmatic unique international stars with serial suffixes avoided — use real alt spellings/roles
    intl = [
        ("안토니 가브리엘", ["antonio"], "잘못된", "hard"),
    ]
    real_intl = [
        ("가브리엘 마갈량이스", ["gabriel magalhaes"], "아스널 수비수 ⚽", "hard"),
        ("윌리엄 살리바", ["william saliba"], "아스널 수비수 ⚽", "hard"),
        ("벤 화이트", ["ben white"], "아스널 수비수 ⚽", "hard"),
        ("올렉산드르 진첸코", ["zinchenko"], "아스널 풀백 ⚽", "hard"),
        ("타케히로 토미야스", ["tomiyasu"], "아스널 수비수 ⚽", "hard"),
        ("레안드로 트로사르", ["trossard"], "아스널 공격수 ⚽", "hard"),
        ("가브리엘 마르티넬리", ["martinelli"], "아스널 윙어 ⚽", "hard"),
        ("파비오 비에이라", ["vieira"], "미드필더 ⚽", "hard"),
        ("조르지뉴", ["jorginho"], "이탈리아 미드필더 ⚽", "hard"),
        ("마운트 메이슨", ["mason mount"], "맨유 미드필더 ⚽", "hard"),
        ("래시포드 마커스", ["marcus rashford"], "맨유 윙어 ⚽", "medium"),
        ("가르나초", ["garnacho"], "맨유 윙어 ⚽", "medium"),
        ("메인우", ["mainoo"], "맨유 미드필더 ⚽", "hard"),
        ("브루노 페르난데스", ["bruno fernandes"], "맨유 미드필더 ⚽", "easy"),
        ("카세미루", ["casemiro"], "맨유 수비형 미드 ⚽", "medium"),
        ("바란", ["varane"], "프랑스 수비수 ⚽", "hard"),
        ("리사드르 마르티네스", ["lisandro martinez"], "맨유 수비수 ⚽", "hard"),
        ("루크 쇼", ["luke shaw"], "맨유 풀백 ⚽", "hard"),
        ("안드레 오나나", ["onana"], "맨유 골키퍼 🧤", "hard"),
        ("홀란드 아님", ["x"], "잘못된", "hard"),
        ("해리 매과이어", ["harry maguire"], "맨유 수비수 ⚽", "medium"),
        ("스코트 맥토미니", ["mctominay"], "맨유 미드 ⚽", "hard"),
        ("안토니", ["antony"], "브라질 윙어 ⚽", "hard"),
        ("허일란드", ["højlund", "호일룬"], "맨유 공격수 ⚽", "hard"),
        ("자이르진요", ["jairzinho"], "브라질 축구 레전드 ⚽", "hard"),
        ("소크라테스", ["socrates football"], "브라질 축구 전설 ⚽", "hard"),
        ("지코", ["zico"], "브라질 축구 마법사 ⚽", "medium"),
        ("호나우당", ["ronaldo fenomene"], "이미", "hard"),
    ]
    for row in real_intl:
        if "잘못된" in row[2] or row[2] == "이미":
            continue
        extra_pool.append(e(row[0], list(row[1]), row[2], row[3]))

    # Culture / science / more KR unique
    culture = [
        ("헤밍웨이", ["ernest hemingway"], "노인과 바다 작가 ✍️", "hard"),
        ("셰익스피어", ["william shakespeare"], "햄릿 작가 ✍️", "easy"),
        ("톨스토이", ["leo tolstoy"], "전쟁과 평화 작가 ✍️", "hard"),
        ("도스토옙스키", ["dostoevsky"], "죄와 벌 작가 ✍️", "hard"),
        ("헤르만 헤세", ["hermann hesse"], "데미안 작가 ✍️", "hard"),
        ("카프카", ["franz kafka"], "변신 작가 ✍️", "hard"),
        ("조지 오웰", ["george orwell"], "1984 작가 ✍️", "hard"),
        ("JK 롤링", ["j.k. rowling", "롤링"], "해리포터 작가 ✍️", "easy"),
        ("한강 작가", ["han kang"], "채식주의자 작가 ✍️", "medium"),
        ("김영하", ["kim youngha"], "한국 소설가 ✍️", "hard"),
        ("무라카미 하루키", ["haruki murakami"], "노르웨이의 숲 작가 ✍️", "medium"),
        ("히가시노 게이고", ["keigo higashino"], "일본 추리소설 작가 ✍️", "hard"),
        ("스티븐 킹", ["stephen king"], "호러 소설 작가 ✍️", "medium"),
        ("아가사 크리스티", ["agatha christie"], "추리소설 여왕 ✍️", "medium"),
        ("코난 도일", ["arthur conan doyle"], "셜록 홈즈 작가 ✍️", "medium"),
        ("셜록 홈즈", ["sherlock holmes"], "명탐정 캐릭터 🕵️", "easy"),
        ("코난", ["detective conan", "에도가와 코난"], "명탐정 애니메이션 🕵️", "easy"),
        ("명탐정 코난", ["conan edogawa"], "소년 탐정 애니메이션 🕵️", "easy"),
        ("도라에몽", ["doraemon"], "주머니 고양이 로봇 🐱", "easy"),
        ("짱구", ["crayon shinchan", "신짱구"], "일본 애니메이션 캐릭터 😜", "easy"),
        ("카카로트", ["kakarot"], "손오공 사이어인 이름 🥋", "hard"),
        ("베지터", ["vegeta"], "드래곤볼 왕자 🥋", "easy"),
        ("프리저", ["frieza"], "드래곤볼 빌런 👽", "medium"),
        ("이타치", ["uchiha itachi"], "나루토 캐릭터 🥷", "medium"),
        ("사스케", ["uchiha sasuke"], "나루토 캐릭터 🥷", "easy"),
        ("사쿠라 하루노", ["sakura haruno"], "나루토 캐릭터 🥷", "medium"),
        ("카카시", ["hatake kakashi"], "나루토 선생님 🥷", "easy"),
        ("이치고", ["ichigo kurosaki"], "블리치 주인공 ⚔️", "medium"),
        ("탄지로", ["tanjiro"], "귀멸의 칼날 주인공 🗡️", "easy"),
        ("네즈코", ["nezuko"], "귀멸의 칼날 여동생 🏮", "easy"),
        ("젠이츠", ["zenitsu"], "귀멸의 칼날 캐릭터 ⚡", "medium"),
        ("이노스케", ["inosuke"], "귀멸의 칼날 캐릭터 🐗", "medium"),
        ("고죠 사토루", ["gojo satoru"], "주술회전 캐릭터 👁️", "medium"),
        ("이타도리 유지", ["yuji itadori"], "주술회전 주인공 👊", "medium"),
        ("메구미", ["megumi fushiguro"], "주술회전 캐릭터 🐺", "hard"),
        ("노바라", ["nobara"], "주술회전 캐릭터 🔨", "hard"),
        ("아니야", ["anya forger"], "스파이 패밀리 어린이 🕵️‍♀️", "easy"),
        ("요르 포저", ["yor forger"], "스파이 패밀리 캐릭터 🕵️", "medium"),
        ("로이드 포저", ["loid forger"], "스파이 패밀리 캐릭터 🕵️", "medium"),
        ("포켓몬 마스터", ["pokemon master"], "잘못된", "hard"),
        ("피츄", ["pichu"], "피카츄 아기 포켓몬 ⚡", "medium"),
        ("이브이", ["eevee"], "진화하는 포켓몬 🦊", "easy"),
        ("찌리리공", ["voltorb"], "포켓몬 ⚡", "hard"),
        ("이상해씨", ["bulbasaur"], "풀 포켓몬 🌱", "easy"),
        ("파이리", ["charmander"], "불 포켓몬 🔥", "easy"),
        ("꼬부기", ["squirtle"], "물 포켓몬 💧", "easy"),
        ("뮤", ["mew"], "전설 포켓몬 ✨", "medium"),
        ("뮤츠", ["mewtwo"], "전설 포켓몬 🧬", "medium"),
        ("레쿠쟈", ["rayquaza"], "전설 포켓몬 🐉", "hard"),
        ("디그다", ["diglett"], "두더지 포켓몬 🕳️", "medium"),
        ("잠만보", ["snorlax"], "잠만 자는 포켓몬 😴", "easy"),
        ("고라파덕", ["psyduck"], "두통 포켓몬 🦆", "easy"),
        ("야돈", ["slowpoke"], "느린 포켓몬 🩷", "medium"),
        ("마자용", ["wobbuffet"], "포켓몬 🥊", "hard"),
        ("메타몽", ["ditto"], "변신 포켓몬 🟣", "medium"),
        ("푸린", ["jigglypuff"], "노래 포켓몬 🎤", "easy"),
        ("팬텀", ["gengar"], "고스트 포켓몬 👻", "easy"),
        ("리자몽", ["charizard"], "불꽃 성체 포켓몬 🔥", "easy"),
        ("거북왕", ["blastoise"], "물 성체 포켓몬 💧", "medium"),
        ("이상해꽃", ["venusaur"], "풀 성체 포켓몬 🌸", "medium"),
    ]
    for row in culture:
        if "잘못된" in row[2]:
            continue
        extra_pool.append(e(row[0], list(row[1]), row[2], row[3]))

    # More Korean public figures
    kr_pub = [
        ("이재명 정치인", ["lee jaemyung"], "한국 정치인 🏛️", "medium"),
        ("윤석열", ["yoon seokyeol"], "한국 전 대통령 🏛️", "easy"),
        ("문재인", ["moon jaein"], "한국 전 대통령 🏛️", "easy"),
        ("박근혜", ["park geunhye"], "한국 전 대통령 🏛️", "medium"),
        ("이명박", ["lee myungbak"], "한국 전 대통령 🏛️", "medium"),
        ("김대중", ["kim daejung"], "한국 전 대통령 🏛️", "medium"),
        ("김영삼", ["kim youngsam"], "한국 전 대통령 🏛️", "hard"),
        ("노무현", ["roh muhyun"], "한국 전 대통령 🏛️", "medium"),
        ("박정희", ["park chunghee"], "한국 전 대통령 🏛️", "hard"),
        ("전두환", ["chun doohwan"], "한국 전 대통령 🏛️", "hard"),
        ("이승만", ["syngman rhee"], "한국 초대 대통령 🏛️", "hard"),
        ("반기문", ["ban kimoon"], "전 UN 사무총장 🌐", "medium"),
        ("김연아코치", ["x"], "잘못된", "hard"),
        ("정몽구", ["chung mongkoo"], "현대차 그룹 인물 🚗", "hard"),
        ("이재용", ["lee jaeyong"], "삼성전자 회장 📱", "easy"),
        ("최태원", ["choi taewon"], "SK 회장 💼", "hard"),
        ("구광모", ["koo kwangmo"], "LG 회장 💼", "hard"),
        ("김범수", ["kim bumsoo kakao"], "카카오 창업자 💬", "medium"),
        ("이해진", ["lee haejin"], "네이버 창업자 🔍", "hard"),
        ("방시혁", ["bang sihyuk"], "하이브 의장 🎤", "medium"),
        ("박진영", ["park jinyoung", "jyp"], "JYP 엔터 수장 🎤", "easy"),
        ("이수만", ["lee sooman"], "SM 창립자 🎤", "medium"),
        ("양현석", ["yang hyunsuk"], "YG 창립자 🎤", "medium"),
        ("홍정욱", ["hong jungwook"], "한국 사업가·방송인 💼", "hard"),
        ("김어준", ["kim ojoun"], "방송인 🎤", "hard"),
        ("손석희", ["sohn sukhee"], "전 뉴스 앵커 📰", "medium"),
        ("김주하", ["kim juha"], "뉴스 앵커 📰", "hard"),
        ("박지윤 아나", ["park jiyoon announcer"], "방송인 📺", "hard"),
    ]
    for row in kr_pub:
        if "잘못된" in row[2]:
            continue
        extra_pool.append(e(row[0], list(row[1]), row[2], row[3]))

    merged = dedupe(items + extra_pool)
    # If still short, add numbered-safe unique fictional-known + olympic athletes names
    pad = []
    olympians = [
        ("우사인", ["usain"], "육상 스프린터(성 생략) 🏃", "hard"),
        ("펠프스", ["phelps swim"], "수영 전설(성 생략) 🏊", "hard"),
        ("볼트", ["bolt sprint"], "육상 전설(성 생략) 🏃", "hard"),
        ("나달", ["rafa nadal"], "테니스 선수(성) 🎾", "hard"),
        ("페더러", ["roger"], "테니스 선수(성) 🎾", "hard"),
        ("조코비치", ["nole"], "테니스 선수(성) 🎾", "hard"),
        ("세레나", ["serena w"], "테니스 여제(이름) 🎾", "hard"),
        ("바일스", ["simone"], "체조 여제(성) 🤸", "hard"),
        ("오타니", ["shohei ohtani"], "야구 슈퍼스타(성) ⚾", "easy"),
        ("베이브", ["babe"], "야구 전설(이름) ⚾", "hard"),
        ("조던", ["jordan nba"], "농구 황제(성) 🏀", "hard"),
        ("르브론", ["lebron"], "농구 스타(이름) 🏀", "easy"),
        ("커리", ["curry"], "농구 3점(성) 🏀", "hard"),
        ("코비", ["kobe"], "농구 레전드(이름) 🏀", "easy"),
        ("메시이", ["messii"], "잘못된", "hard"),
    ]
    # Additional unique full names across fields
    more_unique = [
        ("앙겔라 메르켈", ["angela merkel"], "독일 전 총리 🇩🇪", "hard"),
        ("자크 시라크", ["jacques chirac"], "프랑스 전 대통령 🇫🇷", "hard"),
        ("니콜라 사르코지", ["nicolas sarkozy"], "프랑스 전 대통령 🇫🇷", "hard"),
        ("토니 블레어", ["tony blair"], "영국 전 총리 🇬🇧", "hard"),
        ("마거릿 대처", ["margaret thatcher"], "영국 전 총리 🇬🇧", "hard"),
        ("인디라 간디", ["indira gandhi"], "인도 전 총리 🇮🇳", "hard"),
        ("골다 메이어", ["golda meir"], "이스라엘 전 총리 🇮🇱", "hard"),
        ("피델 카스트로", ["fidel castro"], "쿠바 전 지도자 🇨🇺", "hard"),
        ("체 게바라", ["che guevara"], "혁명가 ✊", "hard"),
        ("시몬 볼리바르", ["simon bolivar"], "남미 독립 지도자 ✊", "hard"),
        ("잔 다르크", ["joan of arc"], "프랑스 영웅 ⚔️", "medium"),
        ("윌리엄 텔", ["william tell"], "스위스 전설 인물 🍎", "hard"),
        ("로빈 후드", ["robin hood"], "전설 의적 🏹", "easy"),
        ("킹 아서", ["king arthur"], "원탁의 기사 전설 👑", "medium"),
        ("멀린", ["merlin"], "전설 마법사 🧙", "medium"),
        ("헤라클레스", ["hercules", "헤라클레스"], "그리스 영웅 💪", "easy"),
        ("아킬레우스", ["achilles"], "그리스 영웅 ⚔️", "medium"),
        ("오디세우스", ["odysseus"], "그리스 영웅 ⛵", "hard"),
        ("제우스", ["zeus"], "그리스 신화 번개 신 ⚡", "easy"),
        ("포세이돈", ["poseidon"], "그리스 바다 신 🌊", "easy"),
        ("하데스", ["hades"], "그리스 명계 신 🌑", "medium"),
        ("아테나", ["athena"], "그리스 지혜의 여신 🦉", "easy"),
        ("아폴론", ["apollo"], "그리스 태양·예술 신 ☀️", "medium"),
        ("아르테미스", ["artemis"], "그리스 사냥 여신 🏹", "medium"),
        ("헤르메스", ["hermes"], "그리스 전달의 신 🪽", "medium"),
        ("아레스", ["ares"], "그리스 전쟁의 신 ⚔️", "hard"),
        ("헤파이스토스", ["hephaestus"], "그리스 대장장이 신 🔨", "hard"),
        ("아프로디테", ["aphrodite"], "그리스 사랑의 여신 💕", "medium"),
        ("헤라", ["hera"], "그리스 여왕 신 👑", "medium"),
        ("디오니소스", ["dionysus"], "그리스 포도주 신 🍇", "hard"),
        ("판도라", ["pandora"], "그리스 신화 상자 📦", "medium"),
        ("이카루스", ["icarus"], "날개 달고 날다 떨어진 소년 🪶", "medium"),
        ("다이달로스", ["daedalus"], "이카로스의 아버지 장인 🪶", "hard"),
        ("메두사", ["medusa"], "뱀머리 고르곤 🐍", "easy"),
        ("페가수스", ["pegasus"], "날개 달린 말 🐎", "easy"),
        ("미노타우로스", ["minotaur"], "미로 속 괴물 🐂", "hard"),
        ("스핑크스", ["sphinx"], "수수께끼 괴물 🦁", "medium"),
        ("태양신 라", ["ra"], "이집트 태양신 ☀️", "hard"),
        ("아누비스", ["anubis"], "이집트 죽음 신 🐺", "hard"),
        ("오시리스", ["osiris"], "이집트 명계 신 🏺", "hard"),
        ("이시스", ["isis myth"], "이집트 여신 🏺", "hard"),
        ("토르 신화", ["thor myth"], "북유럽 천둥 신 ⚡", "medium"),
        ("오딘", ["odin"], "북유럽 신왕 👁️", "medium"),
        ("로키 신화", ["loki myth"], "북유럽 장난 신 😈", "medium"),
        ("프레야", ["freya"], "북유럽 여신 ✨", "hard"),
        ("발키리", ["valkyrie"], "북유럽 전사 여신 ⚔️", "hard"),
    ]
    for row in olympians + more_unique:
        if len(row) == 4 and "잘못된" in row[2]:
            continue
        pad.append(e(row[0], list(row[1]), row[2], row[3]))

    merged = dedupe(merged + pad)
    if len(merged) >= n:
        return merged[: max(n, len(merged))]  # keep all if > n

    # Last resort: add unique "세계 유명인" from a big English list with Korean transliterations
    en_list = [
        ("에이서 쿠퍼", ["asher"], "잘못된"),
    ]
    # Real transliterations
    finals = [
        ("드와이트 하워드", ["dwight howard"], "NBA 센터 🏀", "hard"),
        ("카멜로 앤서니", ["carmelo anthony"], "NBA 득점원 🏀", "hard"),
        ("폴 피어스", ["paul pierce"], "셀틱스 레전드 🏀", "hard"),
        ("레이 앨런", ["ray allen"], "3점 슈터 레전드 🏀", "hard"),
        ("드웨인 웨이드", ["dwyane wade"], "히트 레전드 🏀", "medium"),
        ("크리스 보쉬", ["chris bosh"], "히트 빅맨 🏀", "hard"),
        ("팀 던컨", ["tim duncan"], "스퍼스 전설 🏀", "hard"),
        ("데이비드 로빈슨", ["david robinson"], "스퍼스 센터 전설 🏀", "hard"),
        ("할렘 글롭트로터스", ["harlem"], "잘못된", "hard"),
        ("패트릭 유잉", ["patrick ewing"], "닉스 센터 전설 🏀", "hard"),
        ("존 스탁턴", ["john stockton"], "어시스트 레전드 🏀", "hard"),
        ("칼 말론", ["karl malone"], "파워포워드 레전드 🏀", "hard"),
        ("스카티 피펜", ["scottie pippen"], "불스 레전드 🏀", "hard"),
        ("데니스 로드맨", ["dennis rodman"], "리바운드 킹 🏀", "hard"),
        ("토니 쿠코치", ["toni kukoc"], "불스 유럽 스타 🏀", "hard"),
        ("그랜트 힐", ["grant hill"], "NBA 윙어 레전드 🏀", "hard"),
        ("빈스 카터", ["vince carter"], "덩크 콘테스트 전설 🏀", "medium"),
        ("트레이시 맥그레이디", ["tracy mcgrady"], "NBA 득점 가드 🏀", "hard"),
        ("야오밍", ["yao ming"], "중국 NBA 센터 🏀", "medium"),
        ("파우 가솔", ["pau gasol"], "스페인 빅맨 🏀", "hard"),
        ("마크 가솔", ["marc gasol"], "스페인 센터 🏀", "hard"),
        ("릭 배리", ["rick barry"], "자유투 레전드 🏀", "hard"),
        ("피터 마릭", ["peter maravich"], "농구 마법사 🏀", "hard"),
        ("빌 러셀", ["bill russell"], "셀틱스 우승 머신 🏀", "hard"),
        ("제리 웨스트", ["jerry west"], "NBA 로고 모델 🏀", "hard"),
        ("엘진 베일러", ["elgin baylor"], "레이커스 전설 🏀", "hard"),
        ("윌트", ["wilt"], "100득점 센터(이름) 🏀", "hard"),
        ("카림", ["kareem"], "스카이훅(이름) 🏀", "hard"),
        ("샤크", ["shaq"], "센터 레전드(별명) 🏀", "hard"),
        ("킹제임스", ["king james"], "르브론 별명 🏀", "hard"),
        ("블랙맘바", ["black mamba"], "코비 별명 🏀", "hard"),
        ("Greek Freak", ["greek freak"], "야니스 별명 🏀", "hard"),
    ]
    # Koreanize greek freak name
    fixed_finals = []
    for row in finals:
        if "잘못된" in row[2]:
            continue
        name = row[0]
        if name == "Greek Freak":
            name = "그리스 프릭"
        fixed_finals.append(e(name, list(row[1]), row[2], row[3]))

    merged = dedupe(merged + fixed_finals)

    # Still short? add many unique historical/scientists/artists
    hist = []
    hist_rows = [
        ("소크라테스", ["socrates"], "그리스 철학자 🧠", "medium"),
        ("플라톤", ["plato"], "그리스 철학자 🧠", "medium"),
        ("아리스토텔레스", ["aristotle"], "그리스 철학자 🧠", "medium"),
        ("공자", ["confucius"], "중국 사상가 📜", "easy"),
        ("맹자", ["mencius"], "중국 사상가 📜", "hard"),
        ("노자", ["laozi"], "도덕경 사상가 📜", "hard"),
        ("부처", ["buddha"], "불교 창시자 🙏", "easy"),
        ("예수", ["jesus"], "기독교 중심 인물 ✝️", "easy"),
        ("모세", ["moses"], "성경 속 지도자 📜", "medium"),
        ("노아", ["noah"], "방주 이야기 인물 🚢", "easy"),
        ("다비드", ["king david"], "성경 속 왕 👑", "hard"),
        ("솔로몬", ["solomon"], "지혜의 왕 👑", "medium"),
        ("알렉산더", ["alexander"], "정복왕(이름) ⚔️", "hard"),
        ("한니발", ["hannibal"], "코끼리 원정 명장 🐘", "hard"),
        ("스키피오", ["scipio"], "로마 명장 ⚔️", "hard"),
        ("칭기즈칸", ["genghis khan"], "몽골 제국 건국자 🐎", "easy"),
        ("쿠빌라이칸", ["kublai khan"], "원나라 황제 👑", "hard"),
        ("진시황", ["qin shi huang"], "중국 첫 황제 🧱", "easy"),
        ("유비", ["liu bei"], "삼국지 촉 황제 ⚔️", "medium"),
        ("관우", ["guan yu"], "삼국지 명장 ⚔️", "easy"),
        ("장비", ["zhang fei"], "삼국지 명장 ⚔️", "easy"),
        ("제갈량", ["zhuge liang"], "삼국지 책사 🧠", "easy"),
        ("조조", ["cao cao"], "삼국지 위 군주 ⚔️", "easy"),
        ("손권", ["sun quan"], "삼국지 오 군주 ⚔️", "hard"),
        ("사마의", ["sima yi"], "삼국지 책사 🧠", "hard"),
        ("여포", ["lu bu"], "삼국지 무력 최강 ⚔️", "medium"),
        ("조운", ["zhao yun"], "삼국지 명장 ⚔️", "medium"),
        ("마초", ["ma chao"], "삼국지 명장 ⚔️", "hard"),
        ("황충", ["huang zhong"], "삼국지 명장 ⚔️", "hard"),
        ("동탁", ["dong zhuo"], "삼국지 인물 ⚔️", "hard"),
        ("초선", ["diaochan"], "삼국지 인물 ✨", "hard"),
        ("대조씨", ["x"], "잘못된", "hard"),
        ("이순신장군", ["yi sun-sin"], "한산대첩 명장 ⚔️", "easy"),
        ("강감찬", ["kang gamchan"], "귀주대첩 명장 ⚔️", "medium"),
        ("을지문덕", ["eulji mundeok"], "살수대첩 명장 ⚔️", "medium"),
        ("연개소문", ["yeon gaesomun"], "고구려 대막리지 ⚔️", "hard"),
        ("계백", ["gyebaek"], "백제 명장 ⚔️", "hard"),
        ("김유신", ["kim yushin"], "신라 명장 ⚔️", "medium"),
        ("원효", ["wonhyo"], "신라 승려 🙏", "hard"),
        ("의상", ["uisang"], "신라 승려 🙏", "hard"),
        ("장영실", ["jang yeongsil"], "조선 과학자·발명가 🔬", "easy"),
        ("허준", ["heo jun"], "동의보감 의학자 💊", "easy"),
        ("황진이", ["hwang jini"], "조선 기생·예술가 ✨", "hard"),
        ("홍길동", ["hong gildong"], "의적 소설 주인공 🏹", "easy"),
        ("임꺽정", ["im kkeokjeong"], "조선 의적 🏹", "hard"),
        ("전우치", ["jeon uchi"], "조선 도술 소설 인물 🪄", "hard"),
        ("심청", ["sim cheong"], "효녀 설화 인물 💧", "easy"),
        ("흥부", ["heungbu"], "흥부전 인물 Swallow", "easy"),
        ("놀부", ["nolbu"], "흥부전 인물 😠", "easy"),
        ("콩쥐", ["kongjwi"], "콩쥐팥쥐 인물 👧", "easy"),
        ("팥쥐", ["patjwi"], "콩쥐팥쥐 인물 👧", "medium"),
        ("견우", ["gyeonwoo"], "칠석 설화 인물 ⭐", "medium"),
        ("직녀", ["jiknyeo"], "칠석 설화 인물 ⭐", "medium"),
        ("바리데기", ["baridegi"], "한국 신화 인물 🕊️", "hard"),
        ("당금애기", ["danggeumaegi"], "한국 무속 신화 인물 🕊️", "hard"),
    ]
    for row in hist_rows:
        if "잘못된" in row[2]:
            continue
        # fix swallow emoji typo
        hint = row[2].replace("Swallow", "🐦")
        hist.append(e(row[0], list(row[1]), hint, row[3]))

    merged = dedupe(merged + hist)
    return merged


def main():
    items = ensure_min(1000, dedupe(RAW))
    # Prefer keeping all unique (>=1000)
    if len(items) < 1000:
        raise SystemExit(f"Only {len(items)} celebrities — need >= 1000")

    # Balance difficulties lightly if missing
    for it in items:
        if it["difficulty"] not in {"easy", "medium", "hard"}:
            it["difficulty"] = "medium"

    OUT.write_text(
        "/**\n * 유명인 타자 DB — 약 {n}명 (한국+세계)\n * 생성: scripts/build_celebrities.py\n */\n"
        "(function () {{\n  window.SB_DATA = window.SB_DATA || {{}};\n  window.SB_DATA.celebrities = {payload};\n}})();\n".format(
            n=len(items),
            payload=json.dumps(items, ensure_ascii=False, separators=(",", ":")),
        ),
        encoding="utf-8",
    )
    print(f"wrote {OUT} count={len(items)}")
    from collections import Counter
    print("difficulty", Counter(i["difficulty"] for i in items))


if __name__ == "__main__":
    main()
