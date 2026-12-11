import streamlit as st

st.set_page_config(page_title="대한내면내시경학회", page_icon="🔍", layout="wide")

PAGES = ("홈", "학회소개", "학회소식", "학술대회", "인정의 제도", "교육 및 연수", "회원공간")
NOTICES = (
    ("인정의", "제1회 내면내시경 인정의 자격시험 시행 공고", "회원공간에서 관찰 기록을 작성하며 모의 평가를 체험할 수 있습니다. 평가 항목은 관찰과 해석의 구분, 복수의 가설, 확인 질문입니다."),
    ("필독", "인정의 자격인정 및 관리에 관한 시행세칙 제정", "사례에는 실명과 식별 가능한 정보를 넣지 않습니다. 해석은 가설로 기록하고, 당사자가 직접 답할 수 있는 열린 질문을 남깁니다."),
    ("학회", "대한내면내시경학회 창립 및 초대 회장 취임", "가상 학회 세계관에서 도경록 초대 회장이 취임했습니다. 학회의 첫 활동은 일상 속 이해하기 어려운 생각을 사례로 모으는 일입니다."),
    ("학술", "2027년 창립학술대회 사전 안내", "창립학술대회의 가상 프로그램을 학술대회 메뉴에서 확인할 수 있습니다."),
)
CASES = {
    "친구 관계 · 읽고도 답장을 미룬다": (
        "친구가 메시지를 읽고 이틀 뒤 답했다. 만나서는 대화가 즐거웠다고 말했다.",
        "답장을 미룬다는 건 내 얘기가 중요하지 않다는 뜻 아닌가?",
        ("답을 생각해서 보내려다가 타이밍을 놓쳤을 수 있다.", "메시지의 답장 속도와 관계의 친밀도를 별개로 여길 수 있다."),
        "메시지에 답을 미루게 되는 때는 보통 어떤 상황이야?",
    ),
    "팀 활동 · 다 정한 일을 다시 묻는다": (
        "회의에서 합의한 일정에 대해 동료가 다음 날 다시 논의하자고 했다.",
        "왜 끝난 얘기를 또 꺼내지?",
        ("회의가 끝난 뒤 새 제약을 알게 됐을 수 있다.", "회의 중 반대 의견을 내기 어려웠을 수 있다."),
        "회의 이후 새로 알게 된 점이나 이야기하기 어려웠던 부분이 있었어?",
    ),
    "취향 · 같은 음식을 매번 주문한다": (
        "같은 식당을 여러 번 갔지만 친구는 매번 같은 메뉴를 골랐다.",
        "새 메뉴도 많은데 왜 늘 같은 걸 먹지?",
        ("익숙한 맛 자체가 그 식당을 찾는 이유일 수 있다.", "메뉴 선택에 시간을 쓰지 않는 편이 편할 수 있다."),
        "이 메뉴를 다시 고르게 만드는 게 뭐야?",
    ),
}

st.markdown(
    """
<style>
.block-container {max-width:1180px;padding:1rem 2rem 2rem;}
[data-testid="stHeader"] {display:none;}
.topline {background:#102736;color:#e8f6f7;padding:.55rem 1rem;font-size:.72rem;letter-spacing:.13em;}
.mast {display:flex;align-items:center;gap:14px;padding:22px 0 16px;border-bottom:1px solid #d3e0e5;}
.brandmark {border:1px solid #007a80;border-radius:50%;width:48px;height:48px;display:grid;place-items:center;color:#007a80;font-size:26px;flex:none;}
.brandname {font-size:clamp(18px,3vw,25px);font-weight:850;letter-spacing:-.07em;}
.brandenglish,.micro {font-size:.68rem;letter-spacing:.11em;color:#506d7c;}
.mast .micro {margin-left:auto;text-align:right;}
.st-key-navigation [role="radiogroup"] {justify-content:space-between;flex-wrap:wrap;gap:.15rem .7rem;border-bottom:1px solid #d3e0e5;padding:.2rem 0 .65rem;}
.st-key-navigation label {margin:0!important;min-height:34px;padding:0 .3rem;}
.st-key-navigation label > div:first-child {display:none;}
.st-key-navigation label:has(input:checked) {border-bottom:3px solid #007a80;color:#006f75;font-weight:800;}
.st-key-navigation label:focus-within {outline:2px solid #007a80;}
.hero {display:flex;justify-content:space-between;align-items:center;overflow:hidden;gap:24px;background:linear-gradient(110deg,#102d40,#153f50 65%,#00696e);padding:38px clamp(20px,4vw,56px);color:#f6ffff;min-height:290px;}
.hero .micro {color:#b4e6e5;}
.hero h1 {color:white;font-size:clamp(32px,5vw,57px);font-weight:840;line-height:1.16;margin:.55rem 0 .9rem;padding:0;letter-spacing:-.075em;}
.hero p {color:#e1f2f3;margin:0;line-height:1.7;}
.scope {width:clamp(140px,23vw,244px);aspect-ratio:1;flex:none;border-radius:50%;display:grid;place-items:center;background:repeating-radial-gradient(circle,#9cdbd1 0 35px,#aee5dc 36px,#9cdbd1 37px 52px);position:relative;}
.eye {display:grid;place-items:center;width:47%;aspect-ratio:1;border:1px solid #d7f5ef;border-radius:75% 0;transform:rotate(45deg);}
.pupil {width:54%;aspect-ratio:1;background:#07576a;border:1px solid #d7f5ef;border-radius:50%;position:relative;}
.pupil:after {content:"";width:22%;aspect-ratio:1;background:#d1f8f1;border-radius:50%;position:absolute;inset:19% 0 0 25%;}
.panel,.cert {padding:1.35rem;border:1px solid #d4e2e7;background:#f0f6f7;}
.panel strong {display:block;font-size:1.25rem;margin:.3rem 0;}
.cert {text-align:center;background:#faf7ef;border:4px double #b69b66;min-height:164px;}
.cert small {color:#7c653a;}
.cert strong {display:block;letter-spacing:.34em;font-family:serif;font-size:1.55rem;margin:.35rem 0;}
.banner {border-left:4px solid #007a80;padding:1rem 1.25rem;background:#e9f4f4;}
.footer {margin-top:2rem;padding:1.1rem;background:#102736;color:#dfedf0;font-size:.8rem;}
div.stButton button,div.stDownloadButton button {border-radius:3px;}
@media(max-width:600px) {.block-container{padding:0 .85rem 1rem;}.mast .micro{display:none;}.hero{min-height:0;}.scope{width:72px;}.hero p{font-size:.88rem;}}
</style>
<div class="topline">가상 학회 · PARODY / DESIGN CONCEPT</div>
<div class="mast"><div class="brandmark" aria-hidden="true">◎</div><div><div class="brandname">대한내면내시경학회</div><div class="brandenglish">Korean Society of Inner Endoscopy · KSIE</div></div><div class="micro">EST. 2026<br>KNOW THYSELF · INSIGHT WITHIN</div></div>
""",
    unsafe_allow_html=True,
)


def navigate(page, section=None):
    st.session_state.navigation = page
    st.session_state.section = section


def nav_button(label, page, key, *, primary=False, section=None):
    st.button(
        label, key=key, type="primary" if primary else "secondary",
        on_click=navigate, args=(page, section), width="stretch",
    )


page = st.radio("사이트 메뉴", PAGES, horizontal=True, key="navigation",
                label_visibility="collapsed", on_change=lambda: st.session_state.update(section=None))

if page == "홈":
    st.markdown(
        """<div class="hero"><div><div class="micro">KOREAN SOCIETY OF INNER ENDOSCOPY · EST. 2026</div>
<h1>보이지 않는 내면,<br>새로운 학문의 시작.</h1>
<p>“왜 저렇게 생각하지?”<br>그 질문에서 시작해, 낯선 생각의 맥락을 들여다봅니다.</p></div>
<div class="scope" aria-hidden="true"><div class="eye"><div class="pupil"></div></div></div></div>""",
        unsafe_allow_html=True,
    )
    actions = st.columns(4)
    for column, (label, target, section) in zip(actions, (
        ("사례 관찰 시작 →", "교육 및 연수", None),
        ("학회소개 →", "학회소개", None),
        ("인정의 제도 →", "인정의 제도", None),
        ("인정의 조회 →", "인정의 제도", "lookup"),
    )):
        with column:
            nav_button(label, target, label, primary=target == "교육 및 연수", section=section)

    notices, president = st.columns([1.25, 1], gap="large")
    with notices:
        st.subheader("공지사항")
        for index, (tag, title, _) in enumerate(NOTICES):
            nav_button(f"[{tag}] {title}", "학회소식", f"notice_{index}", section=index)
    with president:
        st.subheader("회장 인사말")
        st.markdown(
            '<div class="panel"><div class="micro">대한내면내시경학회 초대 회장 · 가상 설정</div>'
            '<strong>도경록</strong>보이지 않는 내면을 관찰하고, 성찰의 깊이를 더하는 새로운 학문의 장을 열겠습니다.</div>',
            unsafe_allow_html=True,
        )
        nav_button("인사말 전문 보기 →", "학회소개", "president", section="president")

    st.subheader("내면내시경 인정의 제도")
    program, certificate = st.columns([1.45, 1], gap="large")
    with program:
        st.markdown(
            '<div class="panel"><div class="micro">2027 · FIRST CERTIFICATION</div>'
            '<strong>내면내시경 인정의, 그 첫 번째 시작.</strong>'
            '일상 사례를 관찰하고, 여러 가설을 세우고, 당사자에게 물어볼 질문을 만드는 가상 연수 과정입니다.</div>',
            unsafe_allow_html=True,
        )
        nav_button("제1회 시험 안내 →", "인정의 제도", "exam", section="exam")
    with certificate:
        st.markdown(
            '<div class="cert"><small>KOREAN SOCIETY OF INNER ENDOSCOPY</small>'
            '<strong>인 정 의 증</strong><small>제 KSIE-DEMO-000호</small><p>예시 회원 · 가상 자격 견본</p></div>',
            unsafe_allow_html=True,
        )
    st.markdown('<div class="banner"><div class="micro">2027 KSIE INAUGURAL SYMPOSIUM</div>'
                '<b>제1차 대한내면내시경학회 창립학술대회</b><br>Beyond the Visible · 2027년 상반기 가상 일정</div>',
                unsafe_allow_html=True)
    nav_button("프로그램 보기 →", "학술대회", "program")

elif page == "학회소개":
    st.title("학회소개")
    st.markdown("**내면내시경**은 친구들끼리 만든 말입니다. 누군가의 말이나 행동이 이해되지 않을 때, 그 사람이 무엇을 알고 있었고 무엇을 중요하게 여겼는지 살펴보는 놀이입니다.")
    st.subheader("회장 인사말", anchor="president")
    st.caption("도경록 · 초대 회장 (가상 설정)")
    st.markdown("“왜 저렇게 생각하지?” 친구들끼리 종종 던지는 이 질문을 조금 더 오래 붙잡아 보기로 했습니다. 같은 장면을 보고도 사람마다 다른 이야기를 떠올립니다. 그 차이를 들여다보다 보면 상대의 사정과, 내가 당연하게 여겼던 전제가 함께 보이기도 합니다. 대한내면내시경학회에 오신 걸 환영합니다.")
    nav_button("사례 관찰 시작 →", "교육 및 연수", "about_practice", primary=True)

elif page == "학회소식":
    st.title("공지사항")
    for index, (tag, title, body) in enumerate(NOTICES):
        with st.expander(f"[{tag}] {title}", expanded=st.session_state.get("section") == index):
            st.caption("2026.12.11 · 가상 공지")
            st.write(body)

elif page == "학술대회":
    st.title("제1차 대한내면내시경학회 창립학술대회")
    st.caption("Beyond the Visible · 2027년 상반기 가상 일정")
    st.table([
        {"시간": "14:00", "프로그램": "개회사 · 도경록 초대 회장 (가상)"},
        {"시간": "14:15", "프로그램": "사례 발표 · 읽고도 답장을 미룬다"},
        {"시간": "14:45", "프로그램": "워크숍 · 한 장면에서 서로 다른 가설 만들기"},
        {"시간": "15:30", "프로그램": "라운드테이블 · 상대에게 물어볼 질문의 조건"},
    ])
    nav_button("워크숍 사례 둘러보기 →", "교육 및 연수", "symposium_practice")

elif page == "인정의 제도":
    st.title("내면내시경 인정의 제도")
    st.caption("학회 세계관 속 모의 자격 · 견본")
    with st.expander("인정의 시행세칙", expanded=st.session_state.get("section") is None):
        st.write("가상 과정은 사례 읽기, 관찰 기록 작성, 가설 비교, 확인 질문 만들기로 구성됩니다.")
    with st.expander("제1회 모의 자격시험 안내", expanded=st.session_state.get("section") == "exam"):
        st.write("하나의 사례에서 직접 확인한 사실과 첫 해석을 구분하고, 가능한 설명 두 가지와 열린 질문 하나를 작성합니다.")
    with st.expander("모의 인정의 조회", expanded=st.session_state.get("section") == "lookup"):
        with st.form("mock_lookup"):
            number = st.text_input("견본 번호", placeholder="KSIE-DEMO-000")
            if st.form_submit_button("조회"):
                if number.strip().upper() == "KSIE-DEMO-000":
                    st.success("예시 회원 · KSIE-DEMO-000 · 가상 자격 견본")
                else:
                    st.info("등록된 견본이 없습니다. KSIE-DEMO-000으로 조회해 보세요.")
    nav_button("모의 평가 체험 →", "회원공간", "exam_practice")

elif page == "교육 및 연수":
    st.title("사례 관찰실")
    st.write("장면을 읽고 내 첫 해석을 떠올린 뒤, 같은 행동을 설명할 수 있는 다른 가능성을 살펴보세요.")
    case = st.selectbox("관찰할 사례", tuple(CASES))
    facts, reaction, hypotheses, question = CASES[case]
    st.info(facts)
    st.subheader("첫 반응")
    st.write(reaction)
    with st.expander("가능한 해석과 확인 질문 펼치기"):
        for hypothesis in hypotheses:
            st.write("• " + hypothesis)
        st.write("**직접 물어본다면**")
        st.write(question)
    nav_button("이 사례로 관찰 기록 작성 →", "회원공간", "case_record",
               primary=True, section=case)

else:
    st.title("내면내시경 관찰 기록")
    st.caption("실명과 식별 가능한 정보는 빼고 적어 주세요. 저장한 기록은 현재 세션에서 확인하고 내려받을 수 있습니다.")
    selected = st.session_state.get("section")
    if selected in CASES:
        st.info(CASES[selected][0])
    fields = (
        ("직접 관찰한 사실", "그 사람은 무엇을 했거나 말했나요?"),
        ("내 첫 해석", "나는 왜 그 말이나 행동이 이상하다고 느꼈나요?"),
        ("가능한 설명 1", "당사자가 중요하게 여긴 것이 무엇일까요?"),
        ("가능한 설명 2", "다른 상황이나 사정으로도 설명할 수 있을까요?"),
        ("직접 물어볼 질문", "내 해석을 확인하려면 어떻게 물어볼까요?"),
    )
    with st.form("observation"):
        entries = [st.text_area(label, placeholder=hint, max_chars=2000) for label, hint in fields]
        if st.form_submit_button("관찰 기록 저장", type="primary"):
            cleaned = [entry.strip() for entry in entries]
            if not all(cleaned):
                st.warning("다섯 항목을 모두 입력해 주세요.")
            elif cleaned[2] == cleaned[3]:
                st.warning("두 설명에 서로 다른 가능성을 적어 주세요.")
            else:
                record = (selected, tuple(zip((label for label, _ in fields), cleaned)))
                records = st.session_state.setdefault("records", [])
                if record not in records:
                    records.append(record)
                st.success("관찰 기록을 저장했습니다.")

    records = st.session_state.get("records", [])
    if records:
        st.subheader("저장한 기록")
        for index in range(len(records), 0, -1):
            source, content = records[index - 1]
            with st.expander(f"기록 {index} · {source if source in CASES else '직접 입력한 사례'}"):
                for label, answer in content:
                    st.write(f"**{label}**")
                    st.text(answer)
        document = "\n\n---\n\n".join(
            f"## 기록 {index} · {source if source in CASES else '직접 입력한 사례'}\n\n"
            + "\n\n".join(f"### {label}\n{answer}" for label, answer in content)
            for index, (source, content) in enumerate(records, 1)
        )
        st.download_button("전체 기록 내려받기", document, "ksie-observations.md", "text/markdown")

st.markdown('<div class="footer"><b>대한내면내시경학회</b><br>© 2026 KSIE · 친구들끼리 만든 가상 학회입니다. 학술대회, 인정의 자격, 인물의 직함은 가상 설정입니다.</div>',
            unsafe_allow_html=True)
