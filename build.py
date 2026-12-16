"""조각보 사이트를 만든다.  python build.py

src/<이름>.html 은 본문만 담는다. 머리말·바닥글·메타 태그는 여기서 씌운다.
결과는 사이트 뿌리(index.html)와 <경로>/index.html 로 나온다. 결과 파일은 고치지 말고 src 를 고친다.
"""
from html import escape
from pathlib import Path

SITE = Path(__file__).resolve().parent
SRC = SITE / "src"
URL = "https://jogakbo.github.io/"

# (원본, 나갈 경로, 메뉴 이름, 탭 제목, 설명)
PAGES = [
    ("index", "", None, "조각보: 근거를 대고, 틀린 것을 세는 개인 지식·연구 AI",
     "내 PC에서 도는 개인 지식·연구 AI. 답 속 인용과 수치를 프로그램이 위키 근거와 대조하고, 얼마나 틀리는지 재서 공개합니다."),
    ("guide", "guide/", "시작하기", "시작하기 | 조각보", "조각보를 처음 쓰는 분을 위한 안내: 구성, 쓰는 흐름, 모델 고르기, 결재, 지금 써 볼 수 있는 것."),
    ("guide-first-hour", "guide/first-hour/", None, "처음 1시간 | 조각보",
     "조각보를 설치한 뒤 처음 한 시간: 처음 설정 다섯 단계, 위키에 자료 넣기, 보보에게 첫 질문, 첫 프로젝트를 결재까지."),
    ("guide-keys", "guide/free-keys/", None, "무료 클라우드 키 받기 | 조각보",
     "Google AI Studio, OpenRouter, Cloudflare Workers AI에서 무료 키를 받아 FreeLLMAPI로 묶고 조각보 스튜디오에 붙이는 법."),
    ("guide-wiki", "guide/add-to-wiki/", None, "위키에 자료 넣기 | 조각보",
     "조각보 스튜디오 지식베이스 탭에서 파일, 웹 주소, 글을 위키에 넣고 예제 자료로 먼저 해 보는 법."),
    ("examples", "examples/", "활용 예시", "활용 예시 | 조각보", "연구 정리, 자료 비교, 개인 비서, 여럿이 검토하기, 민감한 자료. 조각보로 일을 맡기는 장면과 받는 결과물."),
    ("research", "research/", "연구", "연구 | 조각보", "조각보를 만들며 직접 재고 공개하는 연구와 그 진행 상황."),
    ("research-playground", "research/playground/", None, "무료 AI 모델 10종의 계산 비교 | 조각보",
     "사랑방에서 클라우드 8종, 로컬 2종 모델에게 같은 돈 계산 질문을 묻고, 적어 낸 식을 기계로 다시 계산한 예비 관찰."),
    ("research-truthful", "research/truthful/", None, "보보가 거짓 '없음'과 근거 없는 수치를 내지 않게 | 조각보",
     "보보의 답 속 인용, 수치, '없다'는 말을 프로그램이 위키 근거와 대조하는 검사기를 붙이기 전과 뒤를 문항 33개로 잰 측정 노트."),
    ("research-compare-opct", "research/compare-opct/", None, "같은 문제, 다른 접근: OPCT와 조각보 | 조각보",
     "AI에게 일을 맡기는 같은 문제를 OPCT와 조각보가 어떻게 다르게 푸는지, 확인한 사실만으로 나란히 놓은 비교 노트."),
    ("news", "news/", "소식", "소식 | 조각보", "조각보와 부품들의 새 버전, 바뀐 점, 공개 소식."),
    ("contact", "contact/", "문의", "문의 | 조각보", "조각보에 질문, 오류 신고, 제안을 보내는 방법."),
    ("terms", "terms/", None, "이용 약관과 개인정보 | 조각보", "조각보 사이트와 소프트웨어 이용 조건, 개인정보 처리 안내."),
]

MARK = ('<svg viewBox="40 34 432 432" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="56" '
        'stroke-linecap="round" stroke-linejoin="round" d="M 176 104 C 206 142 262 162 322 178 C 394 198 422 232 420 306 '
        'C 418 396 372 424 250 422 C 132 420 90 388 94 296 C 98 222 130 196 196 176 C 262 156 318 126 348 78"/></svg>')


def nav(current: str) -> str:
    links = []
    for src, path, label, *_ in PAGES:
        if label:
            cur = ' aria-current="page"' if src == current else ""
            links.append(f'<a href="/{path}"{cur}>{label}</a>')
    links.append('<a href="https://github.com/jogakbo">GitHub</a>')
    return "".join(links)


FOOT = f"""<footer><div class="wrap">
  <div class="foot">
    <div><a class="name" href="/" >{MARK}조각보</a>
      <p style="margin-top:10px">작은 조각을 이어 하나의 쓸모를 만듭니다.<br>Jogakbo is a personal AI team that runs on your own PC.</p></div>
    <div><b>알아보기</b><ul><li><a href="/guide/">시작하기</a></li><li><a href="/guide/first-hour/">처음 1시간</a></li><li><a href="/examples/">활용 예시</a></li><li><a href="/research/">연구</a></li></ul></div>
    <div><b>소식과 문의</b><ul><li><a href="/news/">소식</a></li><li><a href="/contact/">문의</a></li><li><a href="mailto:jogakbo.dev@gmail.com">jogakbo.dev@gmail.com</a></li></ul></div>
    <div><b>코드</b><ul><li><a href="https://github.com/jogakbo">GitHub 조직</a></li><li><a href="https://github.com/jogakbo/brainforge-mcp">brainforge-mcp</a></li><li><a href="https://pypi.org/project/brainforge-mcp/">PyPI</a></li></ul></div>
  </div>
  <div class="legal"><span>© 2026 조각보 Jogakbo</span><span><a href="/terms/">이용 약관과 개인정보</a></span><span>공개한 코드는 MIT 라이선스</span></div>
</div></footer>"""


def page(src: str, path: str, title: str, desc: str) -> str:
    body = (SRC / f"{src}.html").read_text(encoding="utf-8").strip()
    t, d = escape(title), escape(desc)
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t}</title>
<meta name="description" content="{d}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:type" content="website">
<meta property="og:url" content="{URL}{path}">
<meta property="og:image" content="{URL}img/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{URL}{path}">
<link rel="icon" href="/img/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;600;700&family=IBM+Plex+Mono&display=swap">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<a class="skip" href="#main">본문으로 건너뛰기</a>
<header class="wrap top">
  <a class="name" href="/">{MARK}조각보</a>
  <nav aria-label="사이트 메뉴">{nav(src)}</nav>
</header>
<main id="main">
{body}
</main>
{FOOT}
</body>
</html>
"""


def main() -> None:
    for src, path, _label, title, desc in PAGES:
        out = SITE / path / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(src, path, title, desc), encoding="utf-8", newline="\n")
        print("만듦", out.relative_to(SITE))
    (SITE / ".nojekyll").write_text("")
    # 없는 주소로 오면 보여 줄 쪽
    nf = page("index", "", "페이지를 찾을 수 없습니다 | 조각보", "없는 주소입니다.")
    nf = nf.replace((SRC / "index.html").read_text(encoding="utf-8").strip(),
                    '<div class="wrap page-head"><h1>이 조각은 아직 없습니다</h1>'
                    '<p>주소가 바뀌었거나 잘못 입력된 것 같습니다. <a href="/">첫 화면</a>으로 가 보세요.</p></div>')
    (SITE / "404.html").write_text(nf, encoding="utf-8", newline="\n")
    print("만듦 404.html")


if __name__ == "__main__":
    main()
