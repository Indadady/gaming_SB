window.SB_DATA = {
  avatars: ["👦", "😎", "🤓", "🧑‍🚀", "🦊", "🐱", "👾", "🤖", "🐯", "🦄"],

  celebrities: [
    { name: "손흥민", aliases: ["son heungmin", "son", "흥민"], hint: "토트넘 소속 한국 축구 슈퍼스타 ⚽", difficulty: "easy" },
    { name: "BTS", aliases: ["방탄소년단", "bts", "bangtan"], hint: "세계적인 7인조 K-pop 그룹 🎤", difficulty: "easy" },
    { name: "아이유", aliases: ["iu", "이지은"], hint: "가수·배우 · '밤편지'로 유명한 디바 🌙", difficulty: "easy" },
    { name: "메시", aliases: ["리오넬 메시", "messi", "lionel messi"], hint: "아르헨티나 축구 레전드, 월클 GOAT 후보 🐐", difficulty: "easy" },
    { name: "일론 머스크", aliases: ["머스크", "elon musk", "elon"], hint: "테슬라·스페이스X CEO 🚀", difficulty: "easy" },
    { name: "블랙핑크", aliases: ["blackpink", "블핑"], hint: "YG 걸그룹 · How You Like That 🖤💗", difficulty: "easy" },
    { name: "뉴진스", aliases: ["newjeans", "뉴진쓰"], hint: "하이브 걸그룹 · Attention / Ditto 🐰", difficulty: "easy" },
    { name: "피카츄", aliases: ["pikachu"], hint: "노란 전기 포켓몬, 재잘재잘~ ⚡", difficulty: "easy" },
    { name: "해리 포터", aliases: ["harry potter", "해리포터"], hint: "호그와트 마법사 소년 ⚡🧙", difficulty: "easy" },
    { name: "김연아", aliases: ["yuna kim", "연아"], hint: "피겨스케이팅 올림픽 금메달리스트 ⛸️", difficulty: "easy" },
    { name: "유재석", aliases: ["메뚜기", "yoo jaesuk"], hint: "국민 MC · 런닝맨 멤버 🎤", difficulty: "medium" },
    { name: "페이커", aliases: ["이상혁", "faker", "lee sanghyeok"], hint: "T1 미드 · LoL 세계 최강 프로게이머 🎮", difficulty: "medium" },
    { name: "지드래곤", aliases: ["gd", "권지용", "g-dragon"], hint: "빅뱅 리더 · 패션 아이콘 👑", difficulty: "medium" },
    { name: "테일러 스위프트", aliases: ["taylor swift", "테일러스위프트", "테일러"], hint: "미국 팝 스타 · Eras Tour 🎤🐍", difficulty: "medium" },
    { name: "크롱", aliases: ["크롱이"], hint: "뽀로로 친구, 초록 공룡 아기 🦕", difficulty: "medium" },
    { name: "마동석", aliases: ["돈가스", "don lee"], hint: "범죄도시 시리즈의 마석도 형사 💪", difficulty: "medium" },
    { name: "제이홉", aliases: ["j-hope", "정호석", "jhope"], hint: "BTS 메인댄서 · Hope World ☀️", difficulty: "medium" },
    { name: "호날두", aliases: ["크리스티아누 호날두", "ronaldo", "cristiano ronaldo", "cr7"], hint: "포르투갈 축구 스타 · SIUUU ⚽", difficulty: "medium" },
    { name: "카카", aliases: ["카카오프렌즈 라이언이 아님", "ricardo kaka"], hint: "브라질 축구 플레이메이커 (게임 캐릭터 아님!) ⚽", difficulty: "hard" },
    { name: "슈가", aliases: ["민윤기", "suga", "agust d", "윤기"], hint: "BTS 래퍼 · Agust D로도 활동 🎹", difficulty: "hard" },
    { name: "윤아", aliases: ["임윤아", "yoona"], hint: "소녀시대 멤버 · 배우로도 활약 ✨", difficulty: "hard" },
    { name: "닐 암스트롱", aliases: ["neil armstrong", "암스트롱"], hint: "달에 처음 발을 디딘 우주비행사 🌕", difficulty: "hard" },
    { name: "미야자키 하야오", aliases: ["하야오", "hayao miyazaki", "미야자키"], hint: "센과 치히로 · 지브리 거장 감독 🎬", difficulty: "hard" },
    { name: "류현진", aliases: ["hyunjin ryu", "몬스터"], hint: "MLB 출신 한국 좌완 에이스 ⚾", difficulty: "hard" }
  ],

  // landmarks: js/landmarks.js (100곳, Wikimedia 매칭 이미지)

  aiPrompts: [
    {
      prompt: "우주에서 제일 먼저 먹고 싶은 간식은?",
      answers: [
        { text: "우주식 김밥 🍙", points: 30, tags: ["creative"] },
        { text: "별사탕 ⭐", points: 25, tags: ["fun"] },
        { text: "로켓 아이스크림 🚀🍦", points: 40, tags: ["creative"] },
        { text: "그냥 물 💧", points: 10, tags: ["safe"] }
      ]
    },
    {
      prompt: "드래곤을 친구로 만들려면?",
      answers: [
        { text: "불닭볶음면 대접하기 🔥", points: 35, tags: ["fun"] },
        { text: "매일 칭찬해주기 💬", points: 25, tags: ["kind"] },
        { text: "같이 게임하기 🎮", points: 40, tags: ["genz"] },
        { text: "도망치기 🏃", points: 5, tags: ["safe"] }
      ]
    },
    {
      prompt: "타임머신이 있다면 어디로?",
      answers: [
        { text: "공룡 시대 🦕", points: 30, tags: ["adventure"] },
        { text: "미래 도시 2077 🤖", points: 35, tags: ["genz"] },
        { text: "어제 숙제 안 한 나 📚", points: 45, tags: ["funny"] },
        { text: "조선시대 궁궐 🏯", points: 25, tags: ["history"] }
      ]
    },
    {
      prompt: "히어로 능력이 생긴다면?",
      answers: [
        { text: "순간이동 ⚡", points: 30, tags: ["cool"] },
        { text: "투명인간 👻", points: 25, tags: ["fun"] },
        { text: "숙제 자동완성 ✍️", points: 45, tags: ["funny"] },
        { text: "하늘을 나는 능력 🦸", points: 35, tags: ["classic"] }
      ]
    },
    {
      prompt: "무인도에 단 하나 가져갈 물건은?",
      answers: [
        { text: "스마트폰 (+와이파이) 📱", points: 40, tags: ["genz"] },
        { text: "만능 칼 🔪", points: 30, tags: ["survival"] },
        { text: "친구 한 명 🤝", points: 35, tags: ["kind"] },
        { text: "치킨 배달 앱 🍗", points: 20, tags: ["funny"] }
      ]
    },
    {
      prompt: "로봇 강아지 이름을 지어줘!",
      answers: [
        { text: "칩스 🤖🐕", points: 30, tags: ["cute"] },
        { text: "네오 ✨", points: 35, tags: ["cool"] },
        { text: "뽀삐X 🐶", points: 25, tags: ["cute"] },
        { text: "SSD-멍 💾", points: 45, tags: ["funny"] }
      ]
    },
    {
      prompt: "게임 속 최종 보스에게 한마디!",
      answers: [
        { text: "오늘은 내가 이긴다 💪", points: 30, tags: ["hype"] },
        { text: "같이 치킨 먹을래? 🍗", points: 40, tags: ["funny"] },
        { text: "GG WP 🎮", points: 35, tags: ["genz"] },
        { text: "...도망갈게 🚪", points: 10, tags: ["safe"] }
      ]
    },
    {
      prompt: "세상에서 제일 웃긴 직업은?",
      answers: [
        { text: "구름 디자이너 ☁️", points: 40, tags: ["creative"] },
        { text: "슬라임 테스터 🟢", points: 35, tags: ["fun"] },
        { text: "밈 연구소장 😂", points: 45, tags: ["genz"] },
        { text: "프로 낮잠러 😴", points: 30, tags: ["funny"] }
      ]
    },
    {
      prompt: "외계인에게 지구를 한 단어로 소개한다면?",
      answers: [
        { text: "K-콘텐츠 🎬", points: 40, tags: ["genz"] },
        { text: "맛집 천국 🍜", points: 35, tags: ["fun"] },
        { text: "혼란 그 자체 🌀", points: 30, tags: ["funny"] },
        { text: "푸른 행성 🌍", points: 20, tags: ["safe"] }
      ]
    },
    {
      prompt: "완벽한 하루의 시작은?",
      answers: [
        { text: "늦잠 + 브런치 🥞", points: 30, tags: ["chill"] },
        { text: "게임 한 판 🎮", points: 35, tags: ["genz"] },
        { text: "플레이리스트 ON 🎧", points: 40, tags: ["vibe"] },
        { text: "운동부터! 🏃", points: 25, tags: ["healthy"] }
      ]
    }
  ]
};
