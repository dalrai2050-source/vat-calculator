"""선일세무회계 세부 페이지 6개를 같은 틀로 만든다.

개인사업자 기장 페이지(bookkeeping/personal/index.html)의 <head>·상단 메뉴·푸터를 틀로 쓰고,
페이지마다 메타 정보와 <main> 내용만 바꿔 끼운다.
"""
import re
import sys
from pathlib import Path

# 사용법: python3 _tools/build_pages.py  (저장소 최상위에서 실행)
ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
TEMPLATE = (ROOT / "bookkeeping/personal/index.html").read_text(encoding="utf-8")
HEAD = TEMPLATE[: TEMPLATE.index("<main>")]
TAIL = TEMPLATE[TEMPLATE.index("</main>") + len("</main>"):]

# ── 공통 블록 ─────────────────────────────────────────────
METHOD = """
  <section class="block">
    <div class="container">
      <div class="sec-head">
        <div class="eyebrow">선일세무회계는 이렇게 합니다</div>
        <h2>{title}</h2>
      </div>
      <div class="grid g3">
        <div class="card"><div class="num">01</div><h3>대표 세무사 직접 상담</h3><p>첫 상담부터 중요한 세무 판단까지 대표 세무사가 직접 듣고 답합니다.</p></div>
        <div class="card"><div class="num">02</div><h3>바뀌지 않는 담당자</h3><p>10년 이상 근속한 담당자가 해마다 같은 자리에서 관리합니다.</p></div>
        <div class="card"><div class="num">03</div><h3>신고 전 대표 검토</h3><p>모든 신고는 제출 전에 대표 세무사가 한 번 더 확인합니다.</p></div>
      </div>
    </div>
  </section>
"""

VALUE = """
      <div class="value">
        <h3>싼 기장료가 좋은 기장은 아닙니다.<br><em>제대로 된 세무 서비스를 받는 것</em>이 더 중요합니다.</h3>
        <p>선일세무회계는 경력이 짧은 인력이나 자동화 프로그램에만 맡겨 기장료를 낮추는 방식을 택하지 않습니다. 장부는 10년 이상 경력의 담당자가 직접 살피고, 신고 전에는 대표 세무사가 한 번 더 검토합니다. 사장님이 세금 걱정 없이 사업에만 집중하실 수 있도록, 받는 기장료만큼 책임지고 일하겠습니다.</p>
      </div>"""


VALUE_FILING = """
      <div class="value">
        <h3>싼 수수료가 좋은 신고는 아닙니다.<br><em>제대로 검토받는 것</em>이 더 중요합니다.</h3>
        <p>선일세무회계는 경력이 짧은 인력이나 자동화 프로그램에만 맡겨 수수료를 낮추는 방식을 택하지 않습니다. 자료는 10년 이상 경력의 담당자가 직접 살피고, 신고 전에는 대표 세무사가 한 번 더 검토합니다. 사장님이 세금 걱정을 덜 수 있도록, 받는 수수료만큼 책임지고 일하겠습니다.</p>
      </div>"""

PRICE_ROWS = [
    ("p", "개인", "직원이 없고 연 매출 1억 원 이하인 개인사업자", "77,000원"),
    ("p", "개인", "직원이 있거나 연 매출 1억 원 초과인 개인사업자", "110,000원"),
    ("c", "법인", "1인 법인 또는 연 매출 1억 원 이하 소규모 법인", "110,000원"),
    ("c", "법인", "2인 이상 법인 또는 연 매출 1억 원 초과 법인", "165,000원"),
]


def price_section(highlight, title="기장료는 투명하게 안내해 드립니다", intro="사업 형태와 규모에 맞춰 정해진 기준으로 안내합니다."):
    """highlight: 'p'(개인 강조), 'c'(법인 강조), None(강조 없음)"""
    rows = []
    for kind, label, desc, amt in PRICE_ROWS:
        hl = ' class="hl"' if kind == highlight else ""
        tag = "p" if kind == highlight else "c"
        rows.append(f'            <tr{hl}><th scope="row"><span class="kind {tag}">{label}</span>{desc}</th><td class="amt">{amt}<small>VAT 포함</small></td></tr>')
    rows.append('            <tr class="consult"><th scope="row"><span class="kind c">그 외</span>위 기준을 넘는 사업장</th><td class="amt">대표 세무사 상담 후 안내</td></tr>')
    return f"""
  <section class="block" id="price">
    <div class="container">
      <div class="sec-head">
        <div class="eyebrow">기장료 안내</div>
        <h2>{title}</h2>
        <p>{intro}</p>
      </div>
      <div class="price-wrap">
        <table class="price">
          <thead><tr><th>구분</th><th style="text-align:right">월 기장료</th></tr></thead>
          <tbody>
{chr(10).join(rows)}
          </tbody>
        </table>
      </div>
      <p class="price-note">※ 표시 금액은 월 기장료이며 부가가치세(VAT)가 포함된 금액입니다.<br>※ 종합소득세·법인세 신고 때의 세무조정료는 기장료와 별도이며, 상담 때 미리 안내해 드립니다.</p>
{VALUE}
    </div>
  </section>
"""


def fee_section(title, body):
    """기장 없이 신고만 맡기는 경우의 수수료 안내 (금액은 상담 후)"""
    return f"""
  <section class="block" id="price">
    <div class="container">
      <div class="sec-head">
        <div class="eyebrow">수수료 안내</div>
        <h2>{title}</h2>
        <p>{body}</p>
      </div>
      <div class="grid g2">
        <div class="card"><h3>기장을 맡기시는 경우</h3><p>매달 장부를 함께 관리하므로 신고 준비가 훨씬 수월합니다. 월 기장료는 <a href="/bookkeeping/personal/#price">기장료 안내</a>에서 확인하실 수 있습니다.</p></div>
        <div class="card"><h3>신고만 맡기시는 경우</h3><p>자료의 양과 난이도에 따라 달라져, 대표 세무사가 상담 후 정확한 수수료를 안내해 드립니다.</p></div>
      </div>
{VALUE_FILING}
    </div>
  </section>
"""


STORY = """
  <section class="block dark">
    <div class="container">
      <div class="sec-head">
        <div class="eyebrow">장기근속 이야기</div>
        <h2>직원이 오래 일하는 사무실이,<br>거래처를 오래 지킵니다.</h2>
      </div>
      <div class="story">
        <div>
          <p>선일세무회계는 직원이 안정된 환경에서 오래 일할 수 있도록 근무 여건을 먼저 챙깁니다. 일하는 사람이 편안해야 장부 하나하나를 꼼꼼하게 들여다볼 여유가 생기고, 그 꼼꼼함이 곧 거래처가 받는 서비스의 품질이 된다고 믿기 때문입니다.</p>
          <p>그래서 저희 사무실에는 10년 넘게 함께한 직원들이 있습니다. 사장님 사업의 흐름과 사정을 기억하는 담당자가 해마다 같은 자리에서, 같은 수준으로 장부를 챙겨 드립니다.</p>
        </div>
        <div class="pts">
          <div class="pt"><b>좋은 환경에서 일하는 직원</b><span>오래 일할 수 있는 사무실이 숙련된 담당자를 만듭니다.</span></div>
          <div class="pt"><b>높은 품질의 세무 서비스</b><span>숙련된 담당자가 장부의 정확도와 응대의 속도를 지킵니다.</span></div>
          <div class="pt"><b>다시 설명할 필요 없는 관계</b><span>"작년에 말씀드렸잖아요"를 반복하지 않으셔도 됩니다.</span></div>
        </div>
      </div>
    </div>
  </section>
"""


def steps(items, title="상담부터 마무리까지"):
    cards = "\n".join(
        f'        <div class="card step"><div class="n">STEP {i}</div><h3>{h}</h3><p>{p}</p></div>'
        for i, (h, p) in enumerate(items, 1))
    return f"""
  <section class="block alt">
    <div class="container">
      <div class="sec-head">
        <div class="eyebrow">진행 절차</div>
        <h2>{title}</h2>
      </div>
      <div class="steps">
{cards}
      </div>
    </div>
  </section>
"""


def faq(title, items):
    body = "\n".join(f"        <details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)
    return f"""
  <section class="block">
    <div class="container">
      <div class="sec-head">
        <div class="eyebrow">자주 묻는 질문</div>
        <h2>{title}</h2>
      </div>
      <div class="faq">
{body}
      </div>
    </div>
  </section>
"""


def cta(title):
    return f"""
  <section class="cta-band">
    <div class="container">
      <h2>{title}</h2>
      <p>대표 세무사가 직접 사업 현황을 듣고 안내해 드립니다.</p>
      <div class="row">
        <a class="btn primary" href="/#contact">무료 상담 신청</a>
        <a class="btn ghost" href="tel:0323224001">전화 032-322-4001</a>
        <a class="btn kakao" href="https://pf.kakao.com/_UexhxiX/chat" target="_blank" rel="noopener">카카오톡 상담</a>
      </div>
    </div>
  </section>
"""


def hero(crumb, h1, lead, chips, second_btn=("기장료 보기", "#price")):
    chip_html = "\n".join(f'        <span class="chip">{c}</span>' for c in chips)
    return f"""
  <section class="hero">
    <div class="container">
      <div class="crumb"><a href="/">홈</a> › {crumb}</div>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
      <div class="cta">
        <a class="btn primary" href="/#contact">무료 상담 신청</a>
        <a class="btn ghost" href="{second_btn[1]}">{second_btn[0]}</a>
      </div>
      <div class="chips">
{chip_html}
      </div>
    </div>
  </section>
"""


def checks(title, items):
    body = "\n".join(f'        <div class="check">{t}</div>' for t in items)
    return f"""
  <section class="block alt">
    <div class="container">
      <div class="sec-head">
        <div class="eyebrow">이런 고민 있으신가요?</div>
        <h2>{title}</h2>
      </div>
      <div class="checks">
{body}
      </div>
    </div>
  </section>
"""


def incl(title, items, eyebrow="함께 챙기는 업무"):
    body = "\n".join(f'        <div class="item"><b>{b}</b><span>{s}</span></div>' for b, s in items)
    return f"""
  <section class="block alt">
    <div class="container">
      <div class="sec-head">
        <div class="eyebrow">{eyebrow}</div>
        <h2>{title}</h2>
      </div>
      <div class="incl">
{body}
      </div>
    </div>
  </section>
"""


PROPERTY_RISK = """
  <section class="block">
    <div class="container">
      <div class="sec-head">
        <div class="eyebrow">왜 전문가가 필요할까요</div>
        <h2>금액이 큰 만큼,<br>한 번의 실수가 <em class="hl">가산세 폭탄</em>이 됩니다.</h2>
        <p>양도·상속·증여 세금은 금액 자체가 큽니다. 비과세인 줄 알고 신고하지 않았거나 재산을 빠뜨려 적게 신고하면, 원래 세금에 가산세까지 더해 한꺼번에 내야 합니다.</p>
      </div>
      <div class="price-wrap">
        <table class="price">
          <thead><tr><th>잘못 신고하면 붙는 가산세</th><th style="text-align:right">부담</th></tr></thead>
          <tbody>
            <tr><th scope="row">기한 안에 신고하지 않은 경우 (무신고)</th><td class="amt">세액의 20%</td></tr>
            <tr><th scope="row">세금을 적게 신고한 경우 (과소신고)</th><td class="amt">더 낼 세액의 10%</td></tr>
            <tr><th scope="row">거짓·숨김 등 부정한 방법인 경우</th><td class="amt">40%</td></tr>
            <tr><th scope="row">세금을 늦게 낸 경우 (납부지연)</th><td class="amt">하루 0.022%</td></tr>
          </tbody>
        </table>
      </div>
      <p class="price-note">※ 국세기본법 제47조의2(무신고가산세), 제47조의3(과소신고가산세), 제47조의4(납부지연가산세)에 따른 일반적인 기준이며, 구체적인 금액은 사안마다 다릅니다.</p>
    </div>
  </section>
"""

PROPERTY_CARE = """
  <section class="block alt">
    <div class="container">
      <div class="sec-head">
        <div class="eyebrow">묻지 않으신 것까지</div>
        <h2>질문하신 것만 답하지 않습니다.<br>생각지 못한 부분까지 먼저 확인합니다.</h2>
        <p>AI나 검색으로 답을 찾을 수는 있지만, 질문에 담기지 않은 사정까지 알려 주지는 않습니다. 실수는 대부분 '물어볼 생각조차 못 한 곳'에서 생깁니다. 선일세무회계는 상담할 때 아래 항목을 먼저 확인합니다.</p>
      </div>
      <div class="incl">
        <div class="item"><b>세대원 전체의 주택 수</b><span>함께 사는 자녀 명의 주택, 주거용 오피스텔, 분양권 · 입주권까지</span></div>
        <div class="item"><b>10년 안의 증여 기록</b><span>상속인에게 미리 준 재산은 상속세에 합산됩니다</span></div>
        <div class="item"><b>취득 시기와 거주 기간</b><span>비과세 · 감면 요건을 실제로 채웠는지</span></div>
        <div class="item"><b>양도가액 12억 원 초과 여부</b><span>1주택이어도 초과분은 신고 대상입니다</span></div>
        <div class="item"><b>가족 사이 거래</b><span>매매가 증여로 보일 여지가 없는지</span></div>
        <div class="item"><b>신고 · 납부 기한</b><span>예정신고 기한을 넘기지 않도록 먼저 챙깁니다</span></div>
      </div>
    </div>
  </section>
"""

PROPERTY_CASES = """
  <section class="block">
    <div class="container">
      <div class="sec-head">
        <div class="eyebrow">이런 실수, 생각보다 흔합니다</div>
        <h2>"설마 나도?" 하는 순간에<br>가산세가 붙습니다.</h2>
        <p>상담 현장에서 자주 보는 실수를 쉽게 이해하실 수 있도록 예시로 정리했습니다.</p>
      </div>
      <div class="cases">
        <div class="case">
          <span class="tag">양도소득세</span>
          <h3>"집이 한 채뿐이라 1세대 1주택인 줄 알았어요."</h3>
          <p class="story-line">본인 명의 주택은 한 채라 비과세라고 생각하고 집을 팔았습니다. 그런데 아직 분가하지 않고 함께 사는 자녀 명의로 주거용 오피스텔이 한 채 있었습니다.</p>
          <div class="why"><b>무엇이 문제였나</b>1세대 1주택은 본인 혼자가 아니라 <strong>함께 사는 가족(세대) 전체</strong>의 주택 수로 판단합니다. 주거용 오피스텔도 주택 수에 들어가므로 1세대 2주택이 되어 비과세를 받을 수 없었고, 신고하지 않은 양도소득세에 가산세까지 더해졌습니다.</div>
          <p class="law">관련: 소득세법 제88조(1세대의 정의), 제89조(비과세 양도소득)</p>
        </div>
        <div class="case">
          <span class="tag">양도소득세</span>
          <h3>"1세대 1주택 비과세니까 신고할 필요가 없는 줄 알았어요."</h3>
          <p class="story-line">오래 살던 집 한 채를 15억 원에 팔았습니다. 1세대 1주택이라 세금이 없다고 생각해 따로 신고하지 않았습니다.</p>
          <div class="why"><b>무엇이 문제였나</b>1세대 1주택이라도 양도가액이 <strong>12억 원을 넘는 고가주택</strong>이면 12억 원을 넘는 부분에는 양도소득세가 붙고, 신고도 해야 합니다. 기한 안에 신고하지 않아 무신고가산세와 납부지연가산세를 함께 내게 됐습니다.</div>
          <p class="law">관련: 소득세법 제89조 제1항 제3호, 같은 법 시행령 제156조(고가주택의 범위)</p>
        </div>
        <div class="case">
          <span class="tag">상속세</span>
          <h3>"7년 전에 어머니께 받은 돈은 전혀 생각도 못 했어요."</h3>
          <p class="story-line">어머니가 돌아가신 뒤 상속세를 신고했습니다. 그런데 7년 전 어머니께 받은 돈이 있었다는 사실을 잊고 상속재산에 넣지 않았습니다.</p>
          <div class="why"><b>무엇이 문제였나</b>돌아가시기 전 <strong>10년 안에 상속인에게 준 재산</strong>은 상속재산에 다시 더해서 상속세를 계산합니다. 이를 빠뜨려 상속세를 적게 신고한 것이 되어, 나중에 세금과 과소신고가산세가 한꺼번에 나왔습니다.</div>
          <p class="law">관련: 상속세 및 증여세법 제13조(상속세 과세가액)</p>
        </div>
      </div>
      <p class="price-note">※ 위 사례는 실제 상담에서 자주 보는 유형을 이해하기 쉽게 재구성한 예시이며, 특정 고객의 사례가 아닙니다. 실제 세금은 개인 상황에 따라 달라집니다.</p>
    </div>
  </section>
"""

BOOK_STEPS = [
    ("상담 신청", "전화, 카카오톡, 상담 신청서 중 편한 방법으로 연락 주세요."),
    ("대표 세무사 상담", "사업 현황을 듣고 해당 기장료와 필요한 업무를 안내합니다."),
    ("자료 인계", "기존 사무실 자료가 있다면 저희가 넘겨받아 정리합니다."),
    ("매달 전담 관리", "정해진 담당자가 매달 장부를 관리하고, 신고 전 대표 세무사가 검토합니다."),
]
FILING_STEPS = [
    ("상담 신청", "전화, 카카오톡, 상담 신청서 중 편한 방법으로 연락 주세요."),
    ("대표 세무사 상담", "상황을 듣고 필요한 자료와 수수료를 안내합니다."),
    ("자료 정리 · 검토", "담당자가 자료를 정리하고 놓친 공제가 없는지 살핍니다."),
    ("신고 · 결과 안내", "대표 세무사 검토 후 기한 안에 신고하고 결과를 설명해 드립니다."),
]

# ── 페이지별 내용 ───────────────────────────────────────────
PAGES = [
    dict(
        path="bookkeeping/personal", group="세무기장", menu="개인사업자 기장",
        title="개인사업자 기장",
        desc="부천 세무사 선일세무회계의 개인사업자 기장. 대표 세무사가 직접 상담하고, 10년 이상 근속한 담당자가 바뀌지 않고 장부를 관리합니다. 월 기장료 77,000원부터(VAT 포함).",
        main=hero("세무기장 › 개인사업자 기장",
                  "장부는 맡기시고,<br>사장님은 <em>사업에만</em> 집중하세요.",
                  "매달 쌓이는 영수증, 놓치기 쉬운 신고 기한, 해마다 바뀌는 세법. 대표 세무사와 10년 넘게 함께한 담당자가 처음부터 끝까지 챙겨 드립니다.",
                  ["대표 세무사 직접 상담", "10년 이상 근속 담당자", "월 77,000원부터 (VAT 포함)"])
        + checks("하나라도 해당된다면,<br>지금 기장을 점검할 때입니다.", [
            "매달 영수증과 카드 내역 정리에 시간을 너무 많이 씁니다.",
            "부가세·종합소득세 신고 기한이 다가오면 늘 불안합니다.",
            "세무사무실 담당자가 자주 바뀌어 매번 처음부터 설명합니다.",
            "내가 받을 수 있는 공제를 제대로 받고 있는지 모르겠습니다.",
            "직원을 뽑으려는데 원천세·4대보험이 막막합니다.",
            "궁금한 게 생겨도 물어볼 곳이 마땅치 않습니다."])
        + METHOD.format(title="사람이 바뀌지 않는 기장,<br>대표 세무사가 책임지는 기장")
        + incl("기장을 맡기시면, 이 업무를 함께 챙깁니다", [
            ("장부 작성", "복식부기 · 간편장부"),
            ("부가가치세 신고", "매출 · 매입 자료 정리부터 신고까지"),
            ("종합소득세 신고", "매년 5월 신고 준비와 제출"),
            ("원천세 · 4대보험", "직원이 있는 사업장"),
            ("절세 포인트 안내", "신고 전에 미리 알려 드립니다"),
            ("세무 일정 안내", "놓치기 쉬운 신고 기한을 먼저 챙깁니다")], eyebrow="기장에 포함되는 업무")
        + price_section("p")
        + STORY
        + steps(BOOK_STEPS, "상담부터 매달 관리까지")
        + faq("개인사업자 기장, 이런 점이 궁금하셨죠", [
            ("직원이 생기거나 매출이 늘면 기장료가 바뀌나요?", "직원이 생기거나 연 매출이 1억 원을 넘으면 월 110,000원(VAT 포함) 기준이 적용됩니다. 바뀌는 시점은 미리 안내해 드립니다."),
            ("기장료 말고 따로 드는 비용이 있나요?", "종합소득세 신고 때의 세무조정료는 기장료와 별도입니다. 금액은 사업 현황에 따라 달라져, 상담 때 대표 세무사가 미리 정확하게 안내해 드립니다."),
            ("지금 다른 세무사무실에 맡기고 있는데 옮길 수 있나요?", "네, 가능합니다. 기존 사무실에서 받을 자료를 안내해 드리고, 인수인계 절차는 저희가 함께 챙깁니다."),
            ("자료는 어떻게 보내면 되나요?", "카카오톡, 이메일 등 편한 방법으로 보내시면 됩니다. 사무실에 방문하지 않으셔도 됩니다.")])
        + cta("우리 사업장 기장료가 궁금하신가요?"),
    ),
    dict(
        path="bookkeeping/corporate", group="세무기장", menu="법인 기장 · 결산",
        title="법인 기장 · 결산",
        desc="부천 세무사 선일세무회계의 법인 기장·결산. 회계 처리부터 결산, 법인세 세무조정까지 한 팀이 연속해서 관리합니다. 월 기장료 110,000원부터(VAT 포함).",
        main=hero("세무기장 › 법인 기장 · 결산",
                  "법인의 숫자는,<br><em>한 팀이 끝까지</em> 책임집니다.",
                  "매달의 회계 처리부터 연말 결산, 법인세 세무조정까지. 법인 사정을 아는 담당자가 바뀌지 않고 이어서 관리합니다.",
                  ["대표 세무사 직접 상담", "10년 이상 근속 담당자", "월 110,000원부터 (VAT 포함)"])
        + checks("법인 대표님들이 자주 하시는 고민입니다", [
            "법인을 세웠는데 회계 처리를 어디서부터 해야 할지 모르겠습니다.",
            "가지급금, 대표이사 급여처럼 법인만의 문제가 걱정됩니다.",
            "결산 때마다 자료 요청이 몰려 업무가 멈춥니다.",
            "재무제표를 받아도 무슨 뜻인지 설명을 듣기 어렵습니다.",
            "직원이 늘면서 원천세·4대보험 관리가 복잡해졌습니다.",
            "담당자가 바뀔 때마다 법인 사정을 다시 설명합니다."])
        + METHOD.format(title="법인 사정을 아는 담당자가,<br>해마다 이어서 관리합니다")
        + incl("법인 기장을 맡기시면, 이 업무를 함께 챙깁니다", [
            ("회계 처리", "매달 거래 내역 정리와 장부 작성"),
            ("결산 · 재무제표", "결산과 재무제표 작성, 내용 설명"),
            ("법인세 신고", "세무조정과 신고서 제출"),
            ("부가가치세 신고", "예정·확정 신고"),
            ("원천세 · 4대보험", "급여 신고와 4대보험 관리"),
            ("세무 일정 안내", "법인이 챙겨야 할 기한을 먼저 알려 드립니다")], eyebrow="기장에 포함되는 업무")
        + price_section("c")
        + STORY
        + steps(BOOK_STEPS, "상담부터 매달 관리까지")
        + faq("법인 기장, 이런 점이 궁금하셨죠", [
            ("1인 법인도 기장을 맡겨야 하나요?", "법인은 규모와 관계없이 장부를 작성해 법인세를 신고해야 합니다. 1인 법인 또는 연 매출 1억 원 이하 소규모 법인은 월 110,000원(VAT 포함)입니다."),
            ("법인세 신고 때 따로 드는 비용이 있나요?", "법인세 신고 때의 세무조정료는 기장료와 별도입니다. 법인 규모에 따라 달라져 상담 때 미리 안내해 드립니다."),
            ("결산 결과를 설명해 주시나요?", "네. 재무제표를 보내 드리는 데서 끝나지 않고, 주요 숫자의 의미와 다음 해 챙길 점을 함께 설명해 드립니다."),
            ("다른 사무실에서 옮기면 지난 자료는 어떻게 하나요?", "기존 사무실에서 받을 자료를 안내해 드리고, 인수인계 절차는 저희가 함께 챙깁니다.")])
        + cta("우리 법인 기장료가 궁금하신가요?"),
    ),
    dict(
        path="bookkeeping/startup", group="세무기장", menu="신규 창업자",
        title="신규 창업자",
        desc="부천 세무사 선일세무회계의 신규 창업자 세무 상담과 기장. 사업자등록 전 개인·법인 선택부터 첫 신고까지 대표 세무사가 직접 안내합니다.",
        main=hero("세무기장 › 신규 창업자",
                  "사업의 첫걸음,<br><em>세금부터</em> 바르게 시작하세요.",
                  "개인으로 할지 법인으로 할지, 사업자등록은 언제 할지. 처음 정한 방향이 앞으로의 세금을 좌우합니다. 사업자등록 전에 대표 세무사와 먼저 상의하세요.",
                  ["사업자등록 전 상담 권장", "대표 세무사 직접 상담", "첫 신고까지 함께"])
        + checks("창업을 앞두고 이런 점이 막막하시죠", [
            "개인사업자와 법인 중 무엇이 나을지 모르겠습니다.",
            "간이과세와 일반과세 중 어떤 걸 골라야 할지 모르겠습니다.",
            "사업자등록 전에 쓴 인테리어·장비 비용도 인정되는지 궁금합니다.",
            "사업용 계좌와 카드는 어떻게 준비해야 하나요?",
            "첫 부가세 신고가 언제인지, 무엇을 준비해야 하는지 모르겠습니다.",
            "직원을 바로 뽑아도 되는지, 4대보험은 어떻게 하는지 궁금합니다."])
        + METHOD.format(title="처음부터 같은 사람이,<br>사업이 자리 잡을 때까지 함께합니다")
        + incl("창업할 때 이렇게 도와드립니다", [
            ("개인 · 법인 선택 상담", "예상 매출과 계획에 맞춰 비교해 드립니다"),
            ("과세 유형 상담", "간이과세 · 일반과세 중 유리한 쪽 검토"),
            ("사업자등록 안내", "준비 서류와 신청 절차 안내"),
            ("창업 초기 비용 정리", "개업 전 지출의 증빙 챙기는 법 안내"),
            ("첫 신고 준비", "첫 부가세 신고 일정과 준비 자료 안내"),
            ("기장 연결", "사업 시작과 함께 매달 장부 관리")])
        + price_section("p", title="창업 후 기장료도 미리 확인하세요", intro="사업자등록 상담은 부담 없이 받아 보시고, 기장을 맡기시면 아래 기준으로 안내합니다.")
        + STORY
        + steps([
            ("상담 신청", "사업자등록 전에 편한 방법으로 연락 주세요."),
            ("대표 세무사 상담", "사업 계획을 듣고 개인·법인, 과세 유형을 함께 정합니다."),
            ("사업자등록", "준비 서류와 절차를 안내해 드립니다."),
            ("기장 시작", "정해진 담당자가 첫 신고부터 매달 장부를 관리합니다.")], "사업자등록 전부터 첫 신고까지")
        + faq("신규 창업자분들이 자주 물으십니다", [
            ("사업자등록은 언제 해야 하나요?", "사업을 시작한 날부터 20일 이내에 신청해야 합니다. 다만 개업 준비 단계에서 쓴 비용도 있으니, 등록 전에 상담을 받아 보시기를 권합니다."),
            ("개인과 법인 중 무엇이 나은가요?", "예상 매출, 이익 규모, 앞으로의 계획에 따라 달라집니다. 상담 때 사장님 상황에 맞춰 비교해 드립니다."),
            ("창업 상담만 받아도 되나요?", "네, 가능합니다. 상담을 받아 보신 뒤 기장을 맡길지 천천히 결정하셔도 됩니다."),
            ("기장료 외에 따로 드는 비용이 있나요?", "종합소득세·법인세 신고 때의 세무조정료는 기장료와 별도이며, 상담 때 미리 안내해 드립니다.")])
        + cta("창업 준비 중이신가요? 먼저 상의하세요"),
    ),
    dict(
        path="filing/vat-income", group="세무신고", menu="부가세 · 종합소득세",
        title="부가세 · 종합소득세 신고",
        desc="부천 세무사 선일세무회계의 부가가치세·종합소득세 신고 대리. 놓친 공제가 없는지 살피고, 대표 세무사 검토 후 기한 안에 신고합니다.",
        main=hero("세무신고 › 부가세 · 종합소득세",
                  "신고 기한이 다가와도,<br><em>걱정은 저희가</em> 합니다.",
                  "부가가치세와 종합소득세는 사업자라면 매년 돌아오는 신고입니다. 자료 정리부터 공제 검토, 신고까지 경험 많은 담당자와 대표 세무사가 챙깁니다.",
                  ["대표 세무사 최종 검토", "놓친 공제 점검", "기한 내 신고"], second_btn=("수수료 안내", "#price"))
        + checks("신고철마다 이런 고민이 반복되시나요?", [
            "신고 기한을 놓칠까 봐 매번 불안합니다.",
            "홈택스로 혼자 신고하다가 맞게 했는지 확신이 없습니다.",
            "받을 수 있는 공제를 놓치고 있는 것 같습니다.",
            "매입 자료를 어디까지 챙겨야 하는지 모르겠습니다.",
            "신고 후 세금이 생각보다 많이 나와 당황한 적이 있습니다.",
            "소명 요청이나 안내문을 받았는데 어떻게 해야 할지 모르겠습니다."])
        + METHOD.format(title="신고서 한 장에도,<br>경험과 검토를 더합니다")
        + incl("신고를 맡기시면, 이렇게 챙깁니다", [
            ("부가가치세 신고", "매출 · 매입 자료 정리와 신고"),
            ("종합소득세 신고", "매년 5월 소득 정리와 신고"),
            ("공제 · 감면 검토", "받을 수 있는 공제를 빠짐없이 점검"),
            ("증빙 정리 안내", "인정받는 증빙과 부족한 자료 안내"),
            ("신고 결과 설명", "세액이 어떻게 나왔는지 설명"),
            ("다음 신고 준비", "내년을 위해 챙길 점 미리 안내")], eyebrow="신고 업무")
        + fee_section("수수료는 상담 후 정확히 안내합니다", "신고 대리 수수료는 자료의 양과 난이도에 따라 달라집니다.")
        + STORY
        + steps(FILING_STEPS, "자료 정리부터 신고까지")
        + faq("부가세·종합소득세 신고, 이런 점이 궁금하셨죠", [
            ("부가가치세는 언제 신고하나요?", "일반과세자는 1월과 7월에 각각 반기분을 확정신고합니다. 간이과세자는 매년 1월에 한 해분을 신고합니다. 사업자마다 다를 수 있어 상담 때 정확한 일정을 안내해 드립니다."),
            ("종합소득세는 언제 신고하나요?", "지난해 소득을 매년 5월 1일부터 31일까지 신고합니다. 성실신고확인 대상자는 6월 30일까지입니다."),
            ("신고만 맡겨도 되나요?", "네, 가능합니다. 다만 매달 기장을 함께 맡기시면 신고 준비가 훨씬 수월하고 놓치는 부분이 줄어듭니다."),
            ("지난 신고에서 잘못된 부분을 고칠 수 있나요?", "상황에 따라 수정신고나 경정청구로 바로잡을 수 있습니다. 자료를 보고 가능 여부를 안내해 드립니다.")])
        + cta("이번 신고, 맡겨 보시겠어요?"),
    ),
    dict(
        path="filing/corporate-tax", group="세무신고", menu="법인세",
        title="법인세 신고",
        desc="부천 세무사 선일세무회계의 법인세 신고. 결산과 세무조정, 신고까지 대표 세무사 검토를 거쳐 기한 안에 처리합니다.",
        main=hero("세무신고 › 법인세",
                  "법인세 신고,<br><em>결산부터 꼼꼼하게</em> 시작합니다.",
                  "법인세는 1년 동안의 숫자를 정리하는 결산에서 시작합니다. 결산과 세무조정, 신고까지 한 팀이 이어서 처리하고, 신고 전 대표 세무사가 검토합니다.",
                  ["결산 · 세무조정 · 신고", "대표 세무사 최종 검토", "결과 설명까지"], second_btn=("수수료 안내", "#price"))
        + checks("법인세 신고를 앞두고 이런 점이 걱정되시죠", [
            "결산 자료를 무엇부터 준비해야 할지 모르겠습니다.",
            "가지급금이나 대표이사 급여 처리가 걱정됩니다.",
            "받을 수 있는 세액공제·감면을 놓치고 있는 것 같습니다.",
            "재무제표 숫자가 맞는지 확인할 방법이 없습니다.",
            "신고 후 세금이 왜 이렇게 나왔는지 설명을 듣지 못했습니다.",
            "결산 기한이 다가오면 업무가 한꺼번에 몰립니다."])
        + METHOD.format(title="법인의 1년을,<br>정확한 숫자로 마무리합니다")
        + incl("법인세 신고를 맡기시면, 이렇게 챙깁니다", [
            ("결산", "1년 거래를 정리해 재무제표 작성"),
            ("세무조정", "회계와 세법의 차이를 조정"),
            ("세액공제 · 감면 검토", "적용 가능한 공제와 감면 점검"),
            ("법인세 신고", "신고서 작성과 제출"),
            ("지방소득세 신고", "법인지방소득세 신고 안내"),
            ("결과 설명", "세액과 다음 해 챙길 점 설명")], eyebrow="신고 업무")
        + fee_section("수수료는 상담 후 정확히 안내합니다", "법인세 세무조정료는 법인 규모와 거래 내용에 따라 달라집니다.")
        + STORY
        + steps(FILING_STEPS, "결산부터 신고까지")
        + faq("법인세 신고, 이런 점이 궁금하셨죠", [
            ("법인세는 언제 신고하나요?", "사업연도가 끝난 달의 말일부터 3개월 이내에 신고합니다. 12월 결산 법인이라면 다음 해 3월 31일까지입니다. 성실신고확인 대상 법인은 4개월 이내입니다."),
            ("기장을 다른 곳에 맡기고 있어도 법인세 신고만 맡길 수 있나요?", "가능합니다. 다만 결산 자료를 넘겨받아 검토해야 해서, 일정 여유를 두고 미리 상담해 주시기를 권합니다."),
            ("세무조정료는 얼마인가요?", "법인 규모와 거래 내용에 따라 달라져, 상담 때 자료를 보고 정확히 안내해 드립니다."),
            ("가지급금 정리도 도와주시나요?", "네. 현재 상황을 보고 정리 방향과 유의할 점을 대표 세무사가 직접 상담해 드립니다.")])
        + cta("이번 법인세 신고, 미리 상의하세요"),
    ),
    dict(
        path="filing/property", group="세무신고", menu="양도 · 상속 · 증여",
        title="양도 · 상속 · 증여",
        desc="부천 세무사 선일세무회계의 양도소득세·상속세·증여세 상담과 신고. 한 번의 판단이 큰 금액을 좌우하는 만큼 대표 세무사가 직접 상담합니다.",
        main=hero("세무신고 › 양도 · 상속 · 증여",
                  "한 번의 결정이 큰돈을 좌우합니다.<br><em>대표 세무사가 직접</em> 상담합니다.",
                  "부동산을 팔 때, 가족에게 재산을 물려줄 때. 금액이 큰 만큼 한 번 잘못 신고하면 가산세까지 더해져 부담이 크게 늘어납니다. 사장님이 미처 생각하지 못한 부분까지 대표 세무사가 먼저 챙깁니다.",
                  ["대표 세무사 직접 상담", "놓치기 쉬운 부분까지 확인", "신고까지 한 번에"], second_btn=("실수 사례 보기", "#cases"))
        + checks("이런 상황이라면 먼저 상담을 받아 보세요", [
            "집이나 상가를 팔려는데 양도소득세가 얼마나 나올지 궁금합니다.",
            "일시적 2주택 등 비과세가 되는지 확인하고 싶습니다.",
            "부모님께 재산을 물려받게 되어 상속세가 걱정됩니다.",
            "자녀에게 증여하려는데 언제, 얼마를 해야 할지 모르겠습니다.",
            "가족 사이 부동산 거래가 증여로 보이지 않을까 걱정됩니다.",
            "신고 기한이 얼마 남지 않았습니다."])
        + PROPERTY_RISK
        + PROPERTY_CARE
        + PROPERTY_CASES.replace('<section class="block">', '<section class="block" id="cases">', 1)
        + METHOD.format(title="큰 결정일수록,<br>경험 많은 사람이 직접 봐야 합니다")
        + incl("양도 · 상속 · 증여, 이렇게 도와드립니다", [
            ("양도소득세", "예상 세액 계산, 비과세 · 감면 검토, 신고"),
            ("상속세", "상속재산 정리, 공제 검토, 신고"),
            ("증여세", "증여 시기 · 방법 상담, 신고"),
            ("사전 검토", "결정 전에 세금을 미리 비교"),
            ("자료 준비 안내", "필요한 서류를 하나하나 안내"),
            ("신고 결과 설명", "세액이 어떻게 나왔는지 설명")], eyebrow="상담 · 신고 업무")
        + fee_section("수수료는 상담 후 정확히 안내합니다", "재산의 종류와 규모, 사안의 난이도에 따라 달라져 상담 후 안내해 드립니다.")
        + STORY
        + steps([
            ("상담 신청", "결정하기 전에 편한 방법으로 연락 주세요."),
            ("대표 세무사 상담", "상황을 듣고 예상 세금과 선택지를 비교해 드립니다."),
            ("자료 정리 · 검토", "필요한 서류를 안내하고 공제·감면을 꼼꼼히 살핍니다."),
            ("신고 · 결과 안내", "기한 안에 신고하고 결과를 설명해 드립니다.")], "결정 전 상담부터 신고까지")
        + faq("양도·상속·증여, 이런 점이 궁금하셨죠", [
            ("양도소득세는 언제 신고하나요?", "부동산을 양도한 날이 속하는 달의 말일부터 2개월 이내에 예정신고를 합니다."),
            ("상속세 신고 기한은 언제까지인가요?", "상속이 시작된 날이 속하는 달의 말일부터 6개월 이내입니다. 상속인이 모두 해외에 사는 경우 등은 9개월 이내입니다."),
            ("증여세 신고 기한은 언제까지인가요?", "재산을 증여받은 날이 속하는 달의 말일부터 3개월 이내입니다."),
            ("팔기 전에 상담받는 게 좋나요?", "네. 계약 시기와 방법에 따라 세금이 크게 달라질 수 있어, 계약 전에 상담받으시기를 권합니다.")])
        + cta("결정하기 전에, 먼저 상의하세요"),
    ),
]


def build(page):
    html = HEAD
    url = f"https://www.suniltax.co.kr/{page['path']}/"
    full_title = f"{page['title']} | 선일세무회계"
    html = re.sub(r"<title>.*?</title>", f"<title>{full_title}</title>", html, count=1)
    html = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{page["desc"]}">', html, count=1)
    html = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', html, count=1)
    html = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{full_title}">', html, count=1)
    html = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{page["desc"]}">', html, count=1)
    html = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', html, count=1)
    # 현재 페이지 표시
    html = html.replace(' aria-current="page"', "")
    html = html.replace('<div class="menu-item current">', '<div class="menu-item">')
    html = html.replace(f'<a href="/{page["path"]}/">', f'<a href="/{page["path"]}/" aria-current="page">', 1)
    html = html.replace(f'<div class="menu-item">\n        <button type="button" aria-expanded="false">{page["group"]}</button>',
                        f'<div class="menu-item current">\n        <button type="button" aria-expanded="false">{page["group"]}</button>', 1)
    html += "<main>\n" + page["main"] + "</main>" + TAIL
    out = ROOT / page["path"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


for p in PAGES:
    build(p)
