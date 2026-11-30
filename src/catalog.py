"""Public portfolio projects and the vetted career timeline."""

SITE = {
    "name": "손지혁",
    "role": "백엔드 개발자",
    "role_en": "Backend Developer",
    "summary": "빠르게 배우고 바로 적용하는 백엔드 개발자입니다.",
    "email": "jhson0507@gmail.com",
    "github": "https://github.com/SonJi0507",
    "github_label": "github.com/SonJi0507",
    "site": "https://sonji0507.github.io",
}

CAREER = [
    {
        "period": "2025.05 - 현재",
        "org": "주식회사 미피아 (Mippia Inc.)",
        "role": "백엔드 개발자",
        "summary": "음원 분석 API 플랫폼을 구축하고, B2B 결제·과금과 서비스 운영·성능 개선을 맡고 있습니다.",
        "current": True,
    },
    {
        "period": "2023.08 - 2025.03",
        "org": "(주) 얼리페이",
        "role": "백엔드 개발자",
        "summary": "가게 매출 선정산 서비스의 정산·부과 백엔드를 개발하고, 외부 금융사 연동과 보안 대응을 맡았습니다.",
    },
    {
        "period": "2022.08 - 2023.04",
        "org": "웰컴에프앤디(주)",
        "role": "개발자",
        "summary": "금융 데이터 통합 모니터링, 사내 자산관리, 실물자산 Custody 서비스를 개발했습니다.",
    },
    {
        "period": "2021.12 - 2022.07",
        "org": "(주)브랜드콘텐츠",
        "role": "개발자",
        "summary": "수원시청 홈페이지 개발·유지보수와 인공지능 학습용 데이터 구축을 맡았습니다.",
    },
    {
        "period": "2021.04 - 2021.12",
        "org": "개발 커리어 전환",
        "role": "",
        "summary": "인공지능 개발자 양성 교육을 수료하고, 소방안전 AI 예측 경진대회에서 우수상을 받았습니다.",
    },
    {
        "period": "2019.01 - 2021.04",
        "org": "인천공항시설관리 주식회사",
        "role": "전기 및 소방 엔지니어",
        "summary": "인천공항 T1 자동화재탐지설비를 운영·관리했습니다.",
    },
]

PROJECTS = [
    {
        "slug": "our-bible-note",
        "kicker": "개인 프로젝트",
        "when": "2026.03 – 진행 중",
        "title": "OurBibleNote",
        "summary": "관련 성경 구절을 서로 연결해 Graph(Node·Edge)로 한눈에 보여 주는 웹 서비스입니다.",
        "description": "관련 성경 구절을 Graph로 보여 주는 웹 서비스 OurBibleNote. 앱 기본 구조는 완성했고, 구절 간 링크 연결은 진행 중입니다.",
        "overview": "관련 성경 구절을 서로 연결해 Graph(Node·Edge)로 한눈에 보여 주는 웹 서비스입니다. ‘성경이 성경을 해석한다’는 원리를 직접 실천하기 위해 시작한 1인 프로젝트입니다.",
        "problem": "구절 사이의 연결을 한 화면에서 보기 어려웠습니다. 역본을 바꿔도 같은 연결이 유지되어야 했고, 묵상 노트도 그 구절에 두고 싶었습니다.",
        "role": "기획, 개발, 배포, 운영을 혼자 맡았습니다.",
        "stack": ["Django", "DRF", "Python", "Next.js", "React", "TypeScript", "PostgreSQL", "Redis", "Docker", "GitHub Actions", "Playwright"],
        "points": [],
        "results": [],
        "links": [{"label": "ourbiblenote.com", "href": "https://ourbiblenote.com"}],
        "diagram": False,
    },
    {
        "slug": "homelab",
        "kicker": "개인 인프라",
        "when": "진행 중",
        "title": "홈서버",
        "summary": "집 Mac Mini에서 앱과 데이터를 나눠 운영합니다. 앱 Repository와 인프라 Repository를 분리하고, 외부에는 서비스만 엽니다.",
        "description": "집 Mac Mini에서 앱 Repository와 인프라 Repository를 분리해 배포하는 홈서버.",
        "overview": "집 Mac Mini에서 개인 인프라와 배포 환경을 직접 구축하고 운영합니다. 외부에는 서비스에 필요한 부분만 엽니다.",
        "problem": "PostgreSQL, Redis, 파일 Storage, Reverse Proxy는 자주 바꾸지 않습니다. 웹앱은 자주 바꿉니다. 그래서 데이터와 앱을 한곳에 두지 않았습니다.",
        "role": "인프라를 직접 구성하고 운영합니다. 인프라 Repository는 비공개입니다.",
        "stack": ["PostgreSQL", "Redis", "Docker", "Colima", "k3s", "Cloudflare", "Nginx Proxy Manager", "Beszel", "Uptime Kuma"],
        "points": [
            "PostgreSQL, Redis, 파일 Storage, Reverse Proxy는 Host의 Container로 둡니다. 웹앱은 Colima로 띄운 k3s에 올립니다.",
            "앱 Repository는 Container Image만 만듭니다. 비공개인 인프라 Repository가 그 Image를 k3s에 배포합니다.",
            "파일 Storage는 앱마다 접근 권한을 나눕니다. 관리자 계정은 앱에 넣지 않고, 관리 화면은 인터넷에 열지 않습니다.",
            "외부 앱은 공유기 포트를 열지 않습니다. Cloudflare Tunnel로 연결하고, TLS Termination은 Nginx Proxy Manager에서 합니다.",
            "머신과 Container 상태는 Beszel로 보고, 서비스가 떠 있는지는 Uptime Kuma로 확인합니다. 두 대시보드는 인터넷에 열지 않습니다.",
        ],
        "results": [
            "OurBibleNote를 이 구성 위에서 운영합니다.",
            "외부에 공개하는 서비스와 내부 관리 도구를 분리해, 대시보드와 관리 화면은 인터넷에 노출하지 않습니다.",
        ],
        "links": [],
        "diagram": True,
    },
]
