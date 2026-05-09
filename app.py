import streamlit as st

st.set_page_config(
    page_title="PRD Generator | 바이브 코딩 설계도",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
<style>
/* ── 전체 여백 ── */
.block-container { max-width: 860px; padding-top: 2rem; }

/* ── 단계 배지 ── */
.stage-badge {
    display: inline-block;
    background: #eef2ff;
    border-left: 4px solid #4f46e5;
    padding: 5px 14px;
    border-radius: 0 6px 6px 0;
    font-size: 12px;
    font-weight: 700;
    color: #4f46e5;
    letter-spacing: .5px;
    margin-bottom: 6px;
}

/* ── 섹션 카드 ── */
.section-card {
    background: #fafafa;
    border: 1px solid #e5e7eb;
    border-radius: 12px;
    padding: 18px 22px;
    margin-bottom: 14px;
}
.section-title { font-size: 17px; font-weight: 700; margin: 4px 0 6px; }
.section-desc  { font-size: 14px; color: #374151; }
.section-why   { font-size: 13px; color: #6b7280; border-top: 1px solid #e5e7eb;
                  margin-top: 10px; padding-top: 8px; }

/* ── 기술 스택 카드 ── */
.stack-card {
    border-radius: 12px;
    padding: 20px;
    height: 100%;
}
.stack-a { border: 2px solid #4285F4; background: #f8fbff; }
.stack-b { border: 2px solid #7C3AED; background: #faf7ff; }

/* ── 프롬프트 출력 박스 ── */
.prompt-output {
    background: #1e1e2e;
    color: #cdd6f4;
    border-radius: 12px;
    padding: 22px 24px;
    font-family: 'Courier New', monospace;
    font-size: 13px;
    line-height: 1.7;
    white-space: pre-wrap;
    overflow-x: auto;
}

/* ── 진행 표시 ── */
.step-nav {
    display: flex;
    gap: 6px;
    align-items: center;
    margin-bottom: 28px;
    flex-wrap: wrap;
}
.step-dot {
    width: 28px; height: 28px; border-radius: 50%;
    display: inline-flex; align-items: center; justify-content: center;
    font-size: 12px; font-weight: 700;
}
.step-done   { background: #4f46e5; color: white; }
.step-active { background: #818cf8; color: white; box-shadow: 0 0 0 3px #c7d2fe; }
.step-future { background: #e5e7eb; color: #9ca3af; }
.step-line   { flex: 1; height: 2px; background: #e5e7eb; min-width: 20px; }
.step-line-done { background: #4f46e5; }
</style>
""",
    unsafe_allow_html=True,
)

# ── 데이터 정의 ─────────────────────────────────────────────────────────────

PRD_SECTIONS = [
    {
        "id": "vision",
        "stage": "1단계 · 문제 정의",
        "icon": "🎯",
        "title": "Product Vision",
        "desc": "이 앱이 왜 존재하는지, 어떤 문제를 해결하는지 정의합니다.",
        "why": "개발 전 '왜 만드는가'를 명확히 해야 AI가 엉뚱한 방향으로 코드를 짜지 않습니다.",
        "prompt": "사용자가 어떤 결핍을 느끼고 있고, 이 앱이 그 공백을 어떻게 채워주는지 픽사식 스토리 문장으로 정의해 줘.",
    },
    {
        "id": "userflow",
        "stage": "2단계 · 사용자 여정",
        "icon": "🗺️",
        "title": "User Flow",
        "desc": "접속부터 목표 달성까지 사용자의 모든 행동 단계를 시각화합니다.",
        "why": "개발할 화면과 로직의 순서를 확정해 불필요한 재작업을 방지합니다.",
        "prompt": "접속 → 입력 → AI 처리 → 저장 완료까지 단계별 행동 흐름을 번호 목록으로 구체적으로 작성해 줘.",
    },
    {
        "id": "uiux",
        "stage": "3단계 · 화면 설계",
        "icon": "🎨",
        "title": "UI/UX Specs",
        "desc": "Streamlit 위젯과 1:1 매핑된 화면 레이아웃을 설계합니다.",
        "why": "st.camera_input, st.button 등 어떤 함수를 어디에 쓸지 미리 정해야 코딩 지시가 명확해집니다.",
        "prompt": "여백 60% 이상, 핵심 버튼 1개가 돋보이는 애플식 심플 레이아웃을 Streamlit 위젯 함수명과 함께 설계해 줘.",
    },
    {
        "id": "architecture",
        "stage": "4단계 · 기술 설계",
        "icon": "⚙️",
        "title": "Data & AI Architecture",
        "desc": "데이터가 어떤 경로로 흐르고 AI가 어떻게 처리하는지 정의합니다.",
        "why": "입력→AI분석→JSON→저장의 흐름을 코드 작성 전에 확정해야 에러 없이 개발됩니다.",
        "prompt": "이미지가 JSON으로, 그리고 저장소로 들어가는 데이터 구조와 AI 시스템 프롬프트 로직을 작성해 줘.",
    },
    {
        "id": "edgecases",
        "stage": "5단계 · 방어적 설계",
        "icon": "🛡️",
        "title": "Edge Cases",
        "desc": "오류 상황에서 앱이 어떻게 반응해야 하는지 미리 정의합니다.",
        "why": "예외 처리를 미리 설계해야 실제 코딩에서 에러로 작업이 멈추는 일이 없습니다.",
        "prompt": "흐릿한 이미지 업로드, API 통신 실패, 필수 항목 누락 시 AI와 UI가 어떻게 반응할지 시나리오를 포함해 줘.",
    },
    {
        "id": "actionplan",
        "stage": "6단계 · 개발 실행 계획",
        "icon": "🚀",
        "title": "Action Plan (바이브 코딩 가이드)",
        "desc": "비개발자가 AI에게 코딩을 지시할 최적 순서를 역으로 제안합니다.",
        "why": "한 번에 전체 코드를 요청하면 반드시 에러가 납니다. 단계별 프롬프트 체인 순서를 미리 확정합니다.",
        "prompt": "1단계(UI 뼈대) → 2단계(AI 연동) → 3단계(저장소 연동) → 4단계(통합 테스트) 순서로 내가 너에게 질문할 '개발 지시 프롬프트'를 역으로 제안해 줘.",
    },
]

TECH_STACKS = {
    "A": {
        "tag": "안 A",
        "icon": "🏢",
        "name": "Google 풀스택 (엔터프라이즈 안정형)",
        "color": "#4285F4",
        "css_class": "stack-a",
        "components": {
            "Frontend / 배포": "Streamlit → Google Cloud Run",
            "AI / OCR": "Vertex AI — Gemini 1.5 Flash",
            "데이터 저장": "Google Sheets API + BigQuery",
            "사용자 인증": "Google OAuth 2.0 (IAP)",
            "시크릿 관리": "Google Secret Manager",
        },
        "pros": [
            "Google 생태계 완벽 통합 (Sheets·Drive 즉시 연동)",
            "IAM 기반 엔터프라이즈급 보안",
            "트래픽 급증 시 Cloud Run 자동 스케일링",
        ],
        "cons": [
            "GCP 콘솔 초기 설정 복잡 (서비스 계정, API 활성화)",
            "사용량 기반 과금 — 비용 예측 어려움",
            "학습 곡선 : Streamlit 외 GCP 개념 필요",
        ],
        "monthly_cost": "₩50,000 ~ ₩200,000",
        "security": "★★★★★",
        "ease": "★★★☆☆",
        "best_for": "팀 운영·대용량 데이터·기업 보안 요건",
    },
    "B": {
        "tag": "안 B",
        "icon": "⚡",
        "name": "Claude API + Supabase 경량 스택",
        "color": "#7C3AED",
        "css_class": "stack-b",
        "components": {
            "Frontend / 배포": "Streamlit Community Cloud (무료)",
            "AI / OCR": "Anthropic Claude Haiku API",
            "데이터 저장": "Supabase (PostgreSQL + Storage)",
            "사용자 인증": "Supabase Auth (이메일·소셜)",
            "시크릿 관리": "Streamlit Secrets (.toml)",
        },
        "pros": [
            "무료로 시작·배포 가능 (Streamlit Community Cloud)",
            "Claude 한국어 이해도 최고 — 메모 분석 정확도 우수",
            "Supabase Row Level Security로 사용자 데이터 격리",
        ],
        "cons": [
            "무료 tier 동시 접속자 제한 (트래픽 폭증 시 유료 전환 필요)",
            "Google Sheets 직접 연동 불가 (Supabase → Sheets 별도 처리)",
        ],
        "monthly_cost": "₩0 ~ ₩30,000",
        "security": "★★★★☆",
        "ease": "★★★★★",
        "best_for": "개인 프로젝트·빠른 MVP·비용 최소화",
    },
}

# ── 세션 초기화 ──────────────────────────────────────────────────────────────

defaults = {
    "step": 1,
    "core_feature": "",
    "target_user": "",
    "design_philosophy": "",
    "selected_stack": None,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ── 헬퍼 ────────────────────────────────────────────────────────────────────

def go(step: int):
    st.session_state.step = step


def render_step_nav(current: int, total: int = 4):
    labels = ["아이디어 입력", "기술 스택 선택", "PRD 개요 확인", "프롬프트 생성"]
    html = '<div class="step-nav">'
    for i, label in enumerate(labels, start=1):
        if i < current:
            cls = "step-dot step-done"
            icon = "✓"
        elif i == current:
            cls = "step-dot step-active"
            icon = str(i)
        else:
            cls = "step-dot step-future"
            icon = str(i)
        html += f'<span class="{cls}" title="{label}">{icon}</span>'
        if i < total:
            line_cls = "step-line step-line-done" if i < current else "step-line"
            html += f'<span class="{line_cls}"></span>'
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)


def build_prd_prompt() -> str:
    stack = TECH_STACKS[st.session_state.selected_stack]
    stack_lines = "\n".join(
        f"   - {k}: {v}" for k, v in stack["components"].items()
    )
    sections_list = "\n".join(
        f"  {i+1}. **{s['title']}** — {s['desc']}"
        for i, s in enumerate(PRD_SECTIONS)
    )
    return f"""[System Role]
너는 30년 차 수석 프로덕트 매니저(PM)이자 Streamlit UI/UX 최적화 전문가야.
평준화된 방식에서 벗어나, 본질에 집중하는 시스템을 설계하는 것이 너의 목표야.

[Task]
내가 제시하는 아이디어를 바탕으로, 파이썬(Streamlit) 비개발자가
바이브 코딩으로 단번에 에러 없이 웹앱을 개발할 수 있도록
완벽한 PRD(제품 요구사항 정의서)를 마크다운 형식으로 작성해 줘.

[Project Idea]
- 핵심 기능: {st.session_state.core_feature}
- 타겟 사용자: {st.session_state.target_user}
- 디자인 철학: {st.session_state.design_philosophy}

[확정 기술 스택: {stack['tag']} — {stack['name']}]
{stack_lines}

[PRD 목차 (아래 순서 그대로 작성)]
{sections_list}

[추가 지시사항]
- 각 섹션 제목 옆에 해당 개발 단계(1단계·문제정의 ~ 6단계·실행계획)를 배지로 표시해 줘.
- 5단계(Edge Cases)에는 최소 3가지 오류 시나리오를 포함해 줘.
- 6단계(Action Plan)는 내가 AI에게 복붙할 수 있는 실제 프롬프트 형태로 4개 단계를 작성해 줘.
- 전체 분량은 A4 2~3장 수준(마크다운 기준 600~900단어)으로 맞춰 줘."""


def build_coding_prompt() -> str:
    stack = TECH_STACKS[st.session_state.selected_stack]
    stack_name = f"{stack['tag']} — {stack['name']}"
    components_str = ", ".join(stack["components"].values())
    return f"""─────────────────────────────────────────
✅ PRD를 확정했습니다. 이제 코드를 단계별로 작성해 주세요.
기술 스택: {stack_name}
사용 라이브러리: {components_str}
─────────────────────────────────────────

[1단계 프롬프트] ── UI 뼈대 구축
──────────────────────────────
위 PRD의 UI/UX Specs 섹션을 기반으로,
Streamlit으로 아래 조건을 만족하는 app.py 뼈대를 작성해 줘.
- 실제 AI·API 연동 없이 하드코딩 더미 데이터로 화면만 구현
- st.set_page_config, 레이아웃, 버튼, 입력 위젯 포함
- 모든 위젯 함수에 한글 label과 help 파라미터 추가
- 파일: app.py, requirements.txt 동시 출력

[2단계 프롬프트] ── AI 연동
──────────────────────────────
1단계 app.py에 {stack['components'].get('AI / OCR', 'AI')} 연동을 추가해 줘.
- 이미지 업로드 → AI 분석 → JSON 반환까지 구현
- AI 응답 실패 시 st.error()로 사용자에게 안내
- API 키는 st.secrets["API_KEY"] 형태로 처리
- 함수 단위로 분리(analyze_image, parse_response)

[3단계 프롬프트] ── 저장소 연동
──────────────────────────────
2단계 app.py에 {stack['components'].get('데이터 저장', '저장소')} 연동을 추가해 줘.
- AI가 반환한 JSON을 저장소에 append(누적 저장)
- 저장 성공 시 st.success(), 실패 시 st.error() 표시
- 기존 데이터를 st.dataframe()으로 하단에 조회
- 연결 정보는 st.secrets로 관리

[4단계 프롬프트] ── 통합 테스트 & 배포 준비
──────────────────────────────
완성된 app.py를 검토하고 아래 작업을 수행해 줘.
1. Edge Cases 처리: 빈 입력, 흐릿한 이미지, 타임아웃 각각 try-except 추가
2. requirements.txt를 Streamlit Community Cloud 배포 기준으로 버전 고정
3. .streamlit/secrets.toml 샘플 파일(키 목록만, 값은 YOUR_KEY_HERE) 생성
4. README.md에 5분 안에 배포 완료하는 순서를 한글로 작성
─────────────────────────────────────────
💡 각 단계 프롬프트를 Claude 또는 Gemini에 순서대로 붙여넣기 하세요.
   이전 단계 코드를 함께 붙여넣어야 문맥이 유지됩니다.
─────────────────────────────────────────"""


# ── STEP 1 : 아이디어 입력 ────────────────────────────────────────────────────

def step1():
    render_step_nav(1)
    st.title("📋 PRD Generator")
    st.caption("바이브 코딩 설계도 — AI에게 완벽한 PRD를 뽑아내기 위한 프롬프트 생성기")

    st.markdown("---")
    st.subheader("Step 1 · 프로젝트 아이디어를 입력하세요")
    st.markdown(
        "아래 3가지를 구체적으로 적을수록 AI가 정확한 PRD를 출력합니다. "
        "한 문장이라도 괜찮습니다."
    )

    st.session_state.core_feature = st.text_area(
        "핵심 기능 *",
        value=st.session_state.core_feature,
        placeholder="예: 스마트폰으로 메모를 촬영하면, AI가 내용을 분석해 날짜·항목·내용으로 추출하고 자동 저장하는 앱",
        height=100,
        help="이 앱이 단 하나의 기능만 한다면 무엇인지 적어주세요.",
    )
    st.session_state.target_user = st.text_input(
        "타겟 사용자 *",
        value=st.session_state.target_user,
        placeholder="예: 종이 메모를 자주 쓰지만 디지털 정리가 어려운 30~50대 직장인",
        help="누구를 위한 앱인지 적어주세요.",
    )
    st.session_state.design_philosophy = st.text_area(
        "디자인 철학 (선택)",
        value=st.session_state.design_philosophy,
        placeholder="예: 버튼 하나만 보이는 극단적 단순함. 여백이 60% 이상. 결과가 스토리처럼 보이는 화면.",
        height=80,
        help="원하는 분위기나 UX 방향을 자유롭게 적어주세요.",
    )

    if not st.session_state.design_philosophy:
        st.session_state.design_philosophy = (
            "애플처럼 하나의 핵심 버튼만 돋보이는 여백 중심의 심플한 UI. "
            "픽사처럼 사용자의 기록 스토리가 잘 보이는 레이아웃."
        )

    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button("다음 →", type="primary", use_container_width=True):
            if not st.session_state.core_feature or not st.session_state.target_user:
                st.error("핵심 기능과 타겟 사용자는 필수 입력입니다.")
            else:
                go(2)
                st.rerun()


# ── STEP 2 : 기술 스택 선택 ──────────────────────────────────────────────────

def step2():
    render_step_nav(2)
    st.title("⚙️ 기술 스택 선택")
    st.markdown(
        "보안·비용·구현 퀄리티를 기준으로 최적화한 **2가지 안** 중 하나를 선택하세요."
    )

    col_a, col_b = st.columns(2, gap="large")

    for col, key in [(col_a, "A"), (col_b, "B")]:
        s = TECH_STACKS[key]
        with col:
            st.markdown(
                f'<div class="stack-card {s["css_class"]}">',
                unsafe_allow_html=True,
            )
            st.markdown(
                f"### {s['icon']} {s['tag']}\n**{s['name']}**",
            )
            st.markdown("**구성 요소**")
            for comp, val in s["components"].items():
                st.markdown(f"- **{comp}:** {val}")

            st.markdown("**장점**")
            for p in s["pros"]:
                st.markdown(f"✅ {p}")

            st.markdown("**단점**")
            for c in s["cons"]:
                st.markdown(f"⚠️ {c}")

            st.markdown("---")
            col1, col2, col3 = st.columns(3)
            col1.metric("월 비용", s["monthly_cost"])
            col2.metric("보안", s["security"])
            col3.metric("구현 용이", s["ease"])

            st.caption(f"**적합한 경우:** {s['best_for']}")
            st.markdown("</div>", unsafe_allow_html=True)

            btn_label = f"✅ {s['tag']} 선택" if st.session_state.selected_stack == key else f"{s['tag']} 선택"
            if st.button(btn_label, key=f"select_{key}", use_container_width=True,
                         type="primary" if st.session_state.selected_stack == key else "secondary"):
                st.session_state.selected_stack = key
                st.rerun()

    st.markdown("---")
    col_back, _, col_next = st.columns([1, 3, 1])
    with col_back:
        if st.button("← 이전", use_container_width=True):
            go(1); st.rerun()
    with col_next:
        if st.button("다음 →", type="primary", use_container_width=True):
            if not st.session_state.selected_stack:
                st.error("기술 스택을 선택해 주세요.")
            else:
                go(3); st.rerun()


# ── STEP 3 : PRD 개요 확인 ──────────────────────────────────────────────────

def step3():
    render_step_nav(3)
    st.title("📐 PRD 개요 — 단락별 구성")
    stack = TECH_STACKS[st.session_state.selected_stack]
    st.markdown(
        f"선택 스택: **{stack['icon']} {stack['tag']} — {stack['name']}**  \n"
        "아래 6개 단락이 AI에게 전달될 PRD의 뼈대입니다. "
        "각 단락이 **어떤 개발 단계**에 해당하는지 확인하세요."
    )

    for s in PRD_SECTIONS:
        st.markdown(
            f"""
<div class="section-card">
  <div class="stage-badge">{s['stage']}</div>
  <div class="section-title">{s['icon']} {s['title']}</div>
  <div class="section-desc">{s['desc']}</div>
  <div class="section-why">💡 <b>왜 필요한가:</b> {s['why']}</div>
</div>
""",
            unsafe_allow_html=True,
        )

    st.markdown("---")
    col_back, _, col_next = st.columns([1, 3, 1])
    with col_back:
        if st.button("← 이전", use_container_width=True):
            go(2); st.rerun()
    with col_next:
        if st.button("프롬프트 생성 →", type="primary", use_container_width=True):
            go(4); st.rerun()


# ── STEP 4 : 프롬프트 생성 ──────────────────────────────────────────────────

def step4():
    render_step_nav(4)
    st.title("🚀 프롬프트 생성 완료")
    st.markdown(
        "아래 두 가지 프롬프트를 **순서대로** 사용하세요.  \n"
        "**① PRD 요청 프롬프트** → AI에 붙여넣기 → PRD 받기  \n"
        "**② 코딩 지시 프롬프트** → PRD 확정 후 단계별로 코딩 지시"
    )

    st.markdown("---")

    # ① PRD 요청 프롬프트
    st.subheader("① PRD 요청 프롬프트")
    st.caption("Claude / ChatGPT / Gemini 에 그대로 복사해서 붙여넣으세요.")

    prd_prompt = build_prd_prompt()
    st.markdown(
        f'<div class="prompt-output">{prd_prompt}</div>',
        unsafe_allow_html=True,
    )
    st.code(prd_prompt, language=None)

    st.markdown("---")

    # ② 코딩 지시 프롬프트
    st.subheader("② Streamlit 코딩 지시 프롬프트 (4단계)")
    st.caption("PRD를 받아 확정한 뒤, 아래 4개 프롬프트를 1→2→3→4 순서로 사용하세요.")

    coding_prompt = build_coding_prompt()
    st.markdown(
        f'<div class="prompt-output">{coding_prompt}</div>',
        unsafe_allow_html=True,
    )
    st.code(coding_prompt, language=None)

    st.markdown("---")
    st.success(
        "✅ 준비 완료! PRD 요청 프롬프트를 AI에 붙여넣어 PRD를 받은 뒤, "
        "코딩 지시 프롬프트 4단계를 순서대로 실행하면 에러 없이 앱이 완성됩니다."
    )

    col_back, _, col_restart = st.columns([1, 3, 1])
    with col_back:
        if st.button("← 이전", use_container_width=True):
            go(3); st.rerun()
    with col_restart:
        if st.button("처음부터 다시 →", use_container_width=True):
            for k in defaults:
                st.session_state[k] = defaults[k]
            st.rerun()


# ── 라우팅 ──────────────────────────────────────────────────────────────────

STEPS = {1: step1, 2: step2, 3: step3, 4: step4}
STEPS[st.session_state.step]()
