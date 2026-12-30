import os, sys, time, re
IMGV=str(int(time.time()))
_css=os.path.join(sys.argv[1] if len(sys.argv)>1 else '.','assets/css/style.css')
import sys; OUT=sys.argv[1] if len(sys.argv)>1 else '.'
# ---------------- education schedule (매달 이 EDU 블록만 바꾸면 됩니다)
EDU={
 'month':'1월','title':"27.01월 GFC 입문과정 교육일정",'org':'충청법인지역단','updated':"26. 12. 17(목) 기준",
 'period':'채용기간 12.21 ~ 12.31 (2027.01.04 입문교육 시작)',
 'rows':[
  ('TS 및 서류마감','면접','~1/4(월)','',['제출 서류: 동의서, 초본, 통장사본, 경력증명서(3년 이상)','복장: 정장']),
  ('등록 시험 (G0)','','1/5(화) ~ 1/13(수)','총 7일 · 등록시험 1/13(수) 예정 (변동 가능) · 10:00~17:00 (종료시간 인별 변동 가능)',['장소: 17층 교육장 (대전 둔산동 삼성생명빌딩)','대전권은 대중교통 이용, 타지역 교육생은 주차 가능','등록시험 시간은 미확정이며 교육 중 세부일정 공지']),
  ('GTC 입문과정','출/퇴근 대면교육','1/14(목) ~ 1/29(금)','총 12일 · 09:30~17:00',['장소: 17층 교육장','대전권은 대중교통 이용, 타지역 교육생은 주차 가능']),
  ('유경력 입문교육','','1월 7일, 21일','',['장소: 23층 세미나실 (대전 둔산동 삼성생명빌딩)','유경력 후보자만 입과 가능']),
 ],
 'etc':[('RP테스트','단체보험, 법인명의 중심'),('F/T','Field Training을 통해 CM 주관 현장 코칭 및 평가'),('등록심사','좌식교육(GTC 입문과정), RP테스트, F/T 결과를 바탕으로 최종 등록 여부 심사')],
 'notes':['교육장 주소: 대전시 서구 한밭대로 755 (둔산동, 삼성생명빌딩 17층) · 대전 1호선 정부청사역 4번 출구',
          '<b>경력증명서</b>: 국민연금 가입내역서, 고용보험 내역서, 폐업신고서 등 사업장 및 경력 기간이 확인되는 서류',
          '<b>생/손보 유경력자 추가서류</b>: 금융사고 이력이 기재된 보험회사 경력증명서 (직전 2년 한정 / 은행, 증권사 출신 제외)',
          '<b>중식 제공</b>'],
}
EDU_NEXT=[]  # 다음 달 일정이 나오면 같은 형식의 dict를 여기에 추가
# ---------------- 검색 등록 (네이버 서치어드바이저 소유확인 코드는 아래 한 줄만 바꾸면 됩니다)
NAVER_VERIFY='1fe21518c0c64f6dd23f60ab31bf19949fd54d37'
GOOGLE_VERIFY=''
SITE='https://'+open(os.path.join(OUT,'CNAME')).read().strip()
PAGES=[]
def page(fn,title,desc,body):
    PAGES.append(fn)
    url=SITE+'/'+('' if fn=='index.html' else fn)
    seo=f'''<link rel="canonical" href="{url}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="삼성생명 GFC 채용">
<meta property="og:image" content="{SITE}/assets/img/hero.jpg">
<meta property="og:locale" content="ko_KR">
<meta name="keywords" content="삼성생명 GFC 채용, 삼성생명 대전 GFC 채용, 삼성생명 대전GFC, 대전삼성법인지점, 기업재무컨설턴트, 법인컨설턴트, GFC 모집">'''
    if NAVER_VERIFY: seo+=f'\n<meta name="naver-site-verification" content="{NAVER_VERIFY}">'
    if GOOGLE_VERIFY: seo+=f'\n<meta name="google-site-verification" content="{GOOGLE_VERIFY}">'
    body=body.replace('%%EDU_MONTH%%',EDU['month'])
    import re as _re
    body=_re.sub(r'(img/[A-Za-z0-9_\-]+\.(?:jpg|png|svg))(?=[)"\'])',r'\1?v='+IMGV,body)
    html=f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
{seo}
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="assets/css/style.css?v={IMGV}">
<script src="assets/js/config.js?v={IMGV}"></script>
</head>
<body>
<header id="site-header"></header>
<main>
{body}
</main>
<footer id="site-footer"></footer>
<div id="quick-call"></div>
<script src="assets/js/layout.js?v={IMGV}"></script>
</body>
</html>
'''
    open(os.path.join(OUT,fn),'w').write(html)

CTA='''<div class="wrap"><section class="cta cta2"><div class="cta-txt"><span class="cta-eb">JOIN SAMSUNG LIFE GFC</span><h2>지금 바로 삼성생명 GFC의<br class="pc"> 주인공이 되세요</h2><p>망설이는 순간에도 기회는 흘러갑니다. 당신의 잠재력을 믿고 도전하세요.</p></div><div class="cta-btns"><a class="cta-go" href="apply.html">지금 지원하기</a><a class="cta-sub" href="briefing.html">직무설명회 신청</a></div></section></div>'''
def links(items):
    return '<div class="grid">'+''.join(f'<a class="card white" href="{h}"><h3>{t}</h3><p>{d}</p><span class="more">자세히 보기 →</span></a>' for h,t,d in items)+'</div>'

T='삼성생명 대전 GFC 채용'
def pcards(items):
    return '<div class="grid">'+''.join(f'<a class="pcard" href="{h}"><div class="pimg" style="background-image:url(assets/img/{img})"></div><div class="pbody"><h3>{t}</h3><p>{d}</p><span class="more">자세히 보기 →</span></div></a>' for h,img,t,d in items)+'</div>'
# ---------------- index
page('index.html','삼성생명 대전GFC | 홍병원 팀장','기업재무컨설턴트 | 삼성생명 대전삼성법인지점 GFC사업부와 함께 할 인재를 찾습니다.','''
<section class="hero-bg"><div class="wrap">
<div class="hero-txt">
<span class="eyebrow">YOUR EXPERIENCE, YOUR NEXT CAREER</span>
<h1>금융전문가로서의 내일,<br><em>시작부터 달라야 합니다</em></h1>
<p class="lead">당신이 쌓아온 경험과 커리어가 소중한 자산이 되는 곳, <b>삼성생명 GFC</b><br>최고의 환경에서 기업 재무 컨설턴트로 성장하십시오</p>
<div class="btns hero-grid"><a class="btn btn-primary" href="apply.html?type=consult">상담 신청하기</a><a class="btn btn-line" href="briefing.html">직무설명회 신청</a><a class="btn btn-line" href="recruit.html">모집요강 보기</a><a class="btn btn-line" href="education.html">교육일정 보기</a></div>
</div></div></section>
<div class="stats-band"><div class="wrap hero-stats"><div class="grid">
<div class="card"><span class="lbl">전체 월평균</span><strong class="big">508만원</strong></div>
<div class="card"><span class="lbl">1년 이상 활동</span><strong class="big">716만원</strong></div>
<div class="card"><span class="lbl">1년 이상 활동 상위 30%</span><strong class="big c-gold">1,565만원</strong></div>
<div class="card"><span class="lbl">최고 근속</span><strong class="big c-blue">43년</strong></div>
</div><p class="note">월 과세표준 기준 삼성생명 GFC사업부 2025년 평균, 근속은 2026년 2월 말 기준. 개인별 활동 결과에 따라 달라질 수 있습니다.</p></div></div>

<section class="sec"><div class="wrap">
<div class="split"><div class="nc-card"><div class="ec-back"></div><div class="ec"><div class="ec-bar"></div><div class="ec-top"><img class="ec-logo" src="assets/img/logo-sfn-black.png" alt="Samsung Financial Networks"><img class="ec-mdrt" src="assets/img/mdrt.png" alt="MDRT Member" data-mdrt></div><div class="ec-mid"><span class="ec-org" data-s="orgUnit"></span><div class="ec-nm"><strong data-s="manager"></strong><span data-s="managerTitle"></span></div><span class="ec-en">GROUP FINANCIAL CONSULTANT</span></div><div class="ec-bot"><div><em>MOBILE</em><a data-s="phone-link"></a></div><div><em>E-MAIL</em><a data-s="email-link"></a></div><div class="ec-ad"><em>OFFICE</em><span><span data-s="zip"></span> <span data-s="address"></span></span></div></div></div></div>
<div class="sec-head" style="margin:0"><span class="eyebrow">NEW CAREER</span><h2>경험을 전문성으로 이어가는 <span class="c-blue">새로운 커리어</span></h2>
<p>삼성생명 GFC(Group Financial Consultant)는 기업의 보장과 재무 위험을 함께 살피는 법인컨설팅 전문가입니다. 체계적인 양성 프로그램과 지원 시스템을 바탕으로 금융전문가로 성장할 수 있습니다.</p>
<div class="btns"><a class="btn btn-line" href="about.html">GFC 소개 보기</a></div></div></div>
</div></section>

<section class="sec" style="padding-top:0"><div class="wrap">
<div class="sec-head"><h2>정년 없이 이어가는 <span class="c-blue">안정적인 평생직업</span></h2></div>
<div class="grid">
<div class="card"><span class="lbl">주 연령대</span><strong class="big">40~60대</strong></div>
<div class="card"><span class="lbl">최고 연령</span><strong class="big">78세</strong></div>
<div class="card"><span class="lbl">최고 근속</span><strong class="big">43년</strong></div>
</div><p class="note">삼성생명 GFC사업부 2026년 2월 말 위촉 컨설턴트 기준</p>
</div></section>

<section class="sec" style="padding-top:0"><div class="wrap">
<div class="sec-head"><h2>소득이 높은 <span class="c-blue">금융전문가</span></h2></div>
<div class="grid">
<div class="card line"><span class="lbl">전체 월 평균</span><strong class="big">508만원</strong></div>
<div class="card line"><span class="lbl">1년 이상 활동</span><strong class="big">716만원</strong></div>
<div class="card blue"><span class="lbl">1년 이상 활동 상위 30%</span><strong class="big">1,565만원</strong></div>
</div><p class="note">삼성생명 GFC사업부 2025년 평균, 월 과세표준 기준이며 개인별 활동 결과에 따라 달라질 수 있습니다.</p>
</div></section>

<section class="sec sec-tint"><div class="wrap"><div class="grid grid-2">
<div class="card typo t1" data-en="SUPPORT SYSTEM"><h3>삼성만의 지원 시스템</h3><p>초보부터 고능률까지 이어지는 체계적인 양성 과정. 관련 경력이 없는 분도 단계별 교육과 지원을 통해 금융전문가로 성장할 수 있도록 돕습니다.</p></div>
<div class="card typo t3" data-en="TOTAL FINANCE"><h3>종합금융 컨설팅</h3><p>생명보험, 자동차보험, 화재보험, 펀드, 신용카드 등 다양한 금융상품을 바탕으로 고객 상황에 맞는 종합금융 컨설팅을 제공합니다.<br>(해당자격 보유자에 한함)</p></div>
</div></div></section>

<section class="sec region-sec"><div class="wrap">
<div class="sec-head center"><span class="eyebrow">NATIONWIDE</span><h2>전국 어디서나 <span class="c-blue">상담·지원</span> 가능합니다</h2><p>전국 10개 지역단에서 상담과 교육을 진행합니다. 원하는 지역을 누르면 바로 상담 신청서로 이동하며,<br class="pc"> 거주 지역에서 가장 가까운 지점으로 안내해 드립니다.</p></div>
<div class="rgrid"><a class="rcard" href="apply.html?type=consult&amp;region=서울"><span class="rnum">01</span><strong>서울 지역단</strong><p>명동, 명중, 시청, 태평로, 남산, 용산, 선진, 중앙, 정동, 광화문</p><span class="rgo">이 지역으로 상담 신청 →</span></a><a class="rcard" href="apply.html?type=consult&amp;region=삼성"><span class="rnum">02</span><strong>삼성 지역단</strong><p>삼성, 삼성제일, 서울중앙, 서울삼성, 서울, 삼성중앙, 중부, 원주</p><span class="rgo">이 지역으로 상담 신청 →</span></a><a class="rcard" href="apply.html?type=consult&amp;region=강남"><span class="rnum">03</span><strong>강남 지역단</strong><p>압구정, 관훈, 관훈제일, 명문, 청담, 강남삼성, 신강남, 신관훈</p><span class="rgo">이 지역으로 상담 신청 →</span></a><a class="rcard" href="apply.html?type=consult&amp;region=서초"><span class="rnum">04</span><strong>서초 지역단</strong><p>대치, 강남금융, 삼성금융, 코엑스, 뉴코엑스, 테헤란, 강남</p><span class="rgo">이 지역으로 상담 신청 →</span></a><a class="rcard" href="apply.html?type=consult&amp;region=경인"><span class="rnum">05</span><strong>경인 지역단</strong><p>인천, 경일, 경일삼성, 경인금융, 인천삼성, 인천중앙, 경인</p><span class="rgo">이 지역으로 상담 신청 →</span></a><a class="rcard" href="apply.html?type=consult&amp;region=경기"><span class="rnum">06</span><strong>경기 지역단</strong><p>수원, 경원, 동수원, 경기, 안산, 평택, 분당, 판교</p><span class="rgo">이 지역으로 상담 신청 →</span></a><a class="rcard" href="apply.html?type=consult&amp;region=충청"><span class="rnum">07</span><strong>충청 지역단</strong><p>충청, 대전삼성, 대전중앙, 세종, 천안, 천안아산, 서산, 삼성센터, 청주</p><span class="rgo">이 지역으로 상담 신청 →</span></a><a class="rcard" href="apply.html?type=consult&amp;region=부산"><span class="rnum">08</span><strong>부산 지역단</strong><p>부산중앙, 부산제일, 부산, 부산삼성, 신울산, 울산, 창원중앙, 경남삼성, 진주, 부경</p><span class="rgo">이 지역으로 상담 신청 →</span></a><a class="rcard" href="apply.html?type=consult&amp;region=대구"><span class="rnum">09</span><strong>대구 지역단</strong><p>대구삼성, 대구, 대구제일, 대경, 대원, 대성, 영남, 안동, 포항</p><span class="rgo">이 지역으로 상담 신청 →</span></a><a class="rcard" href="apply.html?type=consult&amp;region=호남"><span class="rnum">10</span><strong>호남 지역단</strong><p>광주, 호남, 목포, 전북중앙, 전북, 익산, 전남, 제주</p><span class="rgo">이 지역으로 상담 신청 →</span></a></div></div></section>
<section class="sec"><div class="wrap">
<div class="sec-head"><span class="eyebrow">MORE</span><h2>더 <span class="c-blue">알아보기</span></h2></div>
'''+pcards([('about.html','abouth.jpg','GFC 소개','CEO와 기업을 이해하는 금융 컨설턴트'),('business.html','bizhero.jpg','비즈니스 모델','기업재무 · 퇴직연금 · CEO · 개인보장 4대 컨설팅 영역'),('compensation.html','sedan.jpg','보상 &amp; 비전','소득체계, 신인 수수료, 활동지원제도'),('success.html','succh.jpg','성공스토리','다양한 경력에서 출발한 선배 GFC 사례')])+'''
</div></section>
'''+CTA)

# ---------------- about
page('about.html',f'GFC 소개 | {T}','CEO와 기업을 이해하는 금융 컨설턴트, 삼성생명 GFC를 소개합니다.','''
<section class="phero has-img" style="background-image:url(assets/img/abouth.jpg)"><div class="wrap"><span class="eyebrow">GFC 소개</span><h1>CEO와 기업을 이해하는<br>금융 컨설턴트</h1>
<p>GFC는 기업과 CEO가 경영 과정에서 마주할 수 있는 보장과 재무적 위험을 살피고 필요한 대비를 함께 검토하는 기업재무컨설턴트입니다.</p>
<p class="notice">※ 본 모집은 삼성생명 임직원 채용이 아닌 GFC 컨설턴트 모집입니다.</p></div></section>

<section class="sec"><div class="wrap"><div class="sec-head"><h2>GFC <span class="c-blue">한눈에</span></h2><p>삼성생명 GFC(Group Financial Consultant)는 기업과 CEO의 보장·퇴직연금·CEO 플랜·개인보장 등<br class="pc"> 재무적 과제를 함께 검토하는 기업재무컨설턴트입니다.</p></div>
<table class="tbl">
<tr><th>하는 일</th><td>기업보장·퇴직연금·CEO 플랜·개인보장 검토, 임직원 단체보험, 기업 승계 관련 검토</td></tr>
<tr><th>고객</th><td>5인 이상 국내 기업 81.9만 개(2024 전국사업체조사, 통계청) 규모의 기업보험 시장</td></tr>
<tr><th>활동 연령</th><td>주 활동 연령 40~60대, 최고 연령 78세·최고 근속 43년(2026년 2월 말 위촉 컨설턴트 기준)</td></tr>
<tr><th>교육</th><td>GTC I~IV 단계별 교육, 삼성생명 교육·영업지원 시스템</td></tr>
<tr><th>신분</th><td>임직원 채용이 아닌 위촉 컨설턴트(개인사업자)</td></tr>
<tr><th>보상</th><td>고정급 없이 성과에 따른 수수료. 전체 월평균 과세표준 508만원, 1년 이상 활동 716만원, 1년 이상 활동 상위 30% 1,565만원(2025년 기준)</td></tr>
<tr><th>모집 절차</th><td>직무설명 → 면접(지역단장) → 등록교육 → 최종합격 · 코드 부여</td></tr>
</table></div></section>

<section class="sec sec-tint"><div class="wrap"><div class="grid grid-2">
<div class="card typo t2" data-en="GROUP FINANCIAL CONSULTANT"><span class="eyebrow">GFC란?</span><h3>Group Financial Consultant</h3><p>삼성생명 GFC는 Group Financial Consultant의 약자입니다. 기업보험시장에서 기업과 CEO를 만나 기업보장, 퇴직연금, CEO 관련 플랜 등 다양한 재무적 과제를 함께 살펴봅니다.</p><p>단순히 한 가지 금융상품을 소개하는 것이 아니라 기업의 상황을 이해하고 필요한 대비 방향을 함께 검토하는 일을 합니다.</p></div>
<div class="card typo t3" data-en="CEO's CHALLENGE"><span class="eyebrow">기업과 CEO의 고민</span><h3>기업과 CEO의 고민에서 일이 시작됩니다</h3><p>기업에는 임직원 재해, 퇴직재원, CEO와 임원의 보장, 기업의 지속과 승계 등 여러 재무적 과제가 있습니다. GFC는 이러한 상황을 살펴보고 필요한 영역을 함께 검토합니다.</p>
<ul class="chk two"><li>기업보장</li><li>퇴직연금</li><li>CEO Plan</li><li>개인보장</li></ul>
<p style="font-size:14px">가업승계나 주식가치와 같이 전문적인 세무·회계 판단이 필요한 부분은 관련 전문가의 확인과 협업이 필요합니다.</p></div>
</div></div></section>

<section class="sec"><div class="wrap"><div class="sec-head"><h2>GFC가 만나는 시장은 <span class="c-blue">기업</span>입니다</h2><p>GFC는 개인고객뿐 아니라 기업과 CEO를 중심으로 기업보험시장에서 활동합니다.</p></div>
<div class="grid">
<div class="card"><span class="lbl">5인 이상 국내 기업</span><strong class="big">81.9만 개</strong><p style="font-size:13px">2024년 전국사업체조사, 통계청</p></div>
<div class="card"><span class="lbl">퇴직연금시장</span><strong class="big">432조 원</strong><p style="font-size:13px">2024년 우리나라 퇴직연금 투자백서, 고용노동부</p></div>
<div class="card blue"><span class="lbl">GFC사업부 보유기업</span><strong class="big">39,510개</strong><p style="font-size:13px;color:#E7FFFC">퇴직연금 제외, 2026년 1월 말 기준</p></div>
</div></div></section>

<section class="sec" style="padding-top:0"><div class="wrap"><div class="grid grid-2">
<div class="card typo t1" data-en="CAREER CONTINUES"><h3>경험을 버리지 않고 이어가는 커리어</h3><p>GFC는 한 가지 경력만을 전제로 하는 직업이 아니라 기존의 경험과 관계, 전문성을 새로운 시장에서 활용할 수 있는 커리어입니다.</p><p>2026년 2월 말 위촉 컨설턴트 기준 주 활동 연령대는 40~60대이며, 최고 연령 78세, 최고 근속 43년으로 다양한 연령과 경력의 컨설턴트가 활동하고 있습니다. 주 활동 연령대는 현재 활동 컨설턴트에 대한 통계이며 지원 가능 연령을 의미하지 않습니다.</p><p>관련 자격을 갖춘 경우 생명보험뿐 아니라 자동차보험, 화재보험, 펀드, 신용카드 등으로 상담 영역을 넓힐 수 있습니다.</p></div>
<div class="card typo t2" data-en="NATIONWIDE NETWORK"><h3>전국 조직과 삼성생명의 지원을 기반으로</h3><p>GFC의 활동 뒤에는 전국 조직과 삼성생명의 교육·영업지원 시스템이 있습니다. 2025년 12월 기준 삼성생명 GFC사업부는 전국 12개 지역단, 91개 지점에서 약 6,000명의 컨설턴트가 활동하고 있습니다.</p>
<div class="grid" style="margin-top:8px"><div><strong class="big c-blue">12</strong><span class="lbl"> 지역단</span></div><div><strong class="big c-blue">91</strong><span class="lbl"> 지점</span></div><div><strong class="big c-blue">6,000</strong><span class="lbl">명</span></div></div></div>
</div></div></section>

<section class="sec sec-tint"><div class="wrap"><div class="sec-head"><h2>지원부터 <span class="c-blue">위촉까지</span>의 과정</h2><p class="one">지원 후 직무설명, 면접(지역단장), 등록교육, 최종합격 및 코드 부여 순으로 진행됩니다. 세부 일정은 모집 담당자에게 확인해 주세요.</p></div>
<div class="steps">
<div class="step"><h3>직무설명</h3><p>GFC의 업무와 활동 방식, 지원 제도를 안내합니다.</p></div>
<div class="step"><h3>면접</h3><p>지역단장 면접을 통해 지원자의 경험과 활동 적합성을 확인합니다.</p></div>
<div class="step"><h3>등록교육</h3><p>위촉 및 활동에 필요한 등록교육을 진행합니다.</p></div>
<div class="step"><h3>최종합격 · 코드 부여</h3><p>등록교육을 마친 뒤 최종합격자에게 GFC 코드가 부여됩니다.</p></div>
</div></div></section>

<section class="sec"><div class="wrap"><div class="sec-head"><h2>궁금한 내용을 더 <span class="c-blue">자세히</span> 확인해보세요</h2></div>
'''+links([('business.html','비즈니스 모델 보기','GFC가 실제 기업을 만나 하는 일'),('recruit.html','모집요강 보기','지원조건과 시작과정'),('compensation.html','보상 &amp; 비전','소득과 성장경로')])+'</div></section>'+CTA)

# ---------------- recruit
page('recruit.html',f'모집요강 | {T}','삼성생명 GFC 지원 자격, 위촉 절차, GTC 교육 과정을 안내합니다.','''
<section class="phero has-img" style="background-image:url(assets/img/rech.jpg)"><div class="wrap"><span class="eyebrow">모집요강</span><h1>기업과 CEO를 만나는 일,<br>시작 전에 알아보세요</h1>
<p>삼성생명 GFC는 기업의 보장과 재무적 과제를 상담하는<br class="pc"> 기업재무컨설턴트입니다.<br class="pc"> 위촉 형태와 활동 내용, 교육 과정을 살펴보고 지원을 준비하세요.</p>
<p class="notice">※ 본 모집은 삼성생명 임직원 채용이 아닌 GFC 위촉 컨설턴트 모집입니다.<br class="pc"> 세부 자격과 위촉 조건은 모집 담당자에게 확인해 주세요.</p></div></section>

<section class="sec"><div class="wrap"><div class="sec-head"><h2>지원 대상과 <span class="c-blue">자격</span></h2><p>이전 경력과 지원 전 자격에 관계없이 새롭게 시작할 수 있습니다.</p></div>
<div class="grid">
<div class="card lite" data-en="NO LICENSE"><h3>자격 없이 지원 가능</h3><p>지원 전 단계에서는 보험 관련 필수 자격이나 활동 자격이 없어도 지원할 수 있습니다. 필요한 교육과 절차는 지원 후 안내받습니다.</p></div>
<div class="card lite" data-en="ANY CAREER"><h3>이전 경력 무관</h3><p>이전에 어떤 일을 했는지와 관계없이 지원할 수 있습니다. 교육과 양성 프로그램을 통해 GFC 활동을 준비합니다.</p></div>
<div class="card lite" data-en="WHO CAN APPLY"><h3>지원 자격</h3><p>고등학교 졸업 이상 학력의 남녀를 대상으로 모집합니다.</p></div>
</div></div></section>

<section class="sec exp-sec" style="padding-top:0"><div class="wrap"><div class="sec-head"><h2>이런 경험이 <span class="c-blue">도움이 됩니다</span></h2><p>아래는 GFC 업무를 이해하기 위한 참고 경험이며, 필수 자격이나 우대조건을 뜻하지 않습니다.</p></div>
<div class="grid">
<div class="card lite" data-en="SALES &amp; B2B"><h3>영업 · B2B · 고객관리</h3><p>고객의 이야기를 듣고 관계를 이어온 경험</p></div>
<div class="card lite" data-en="FINANCE"><h3>금융 · 재무 · 컨설팅</h3><p>재무 자료를 읽고 과제를 정리하거나 해결 방향을 설명해 본 경험</p></div>
<div class="card lite" data-en="LICENSE &amp; SKILLS"><h3>자료 정리 · 설명 · 관련 자격</h3><p>문서 정리와 제안 경험, 금융·세무·회계 관련 자격</p></div>
</div></div></section>

<section class="sec sec-tint"><div class="wrap"><div class="sec-head"><h2>지원부터 위촉까지, <span class="c-blue">네 단계</span>로 진행됩니다</h2></div>
<div class="steps">
<div class="step"><h3>직무설명</h3><p>GFC의 업무와 활동 방식, 지원 제도를 안내합니다.</p></div>
<div class="step"><h3>TS (지역단장 면접)</h3><p>지원자의 경험과 활동 적합성을 확인합니다.</p></div>
<div class="step"><h3>등록교육</h3><p>위촉 및 활동에 필요한 등록교육을 진행합니다.</p></div>
<div class="step"><h3>최종합격 · 코드 부여</h3><p>등록교육을 마친 뒤 최종합격자에게 GFC 코드가 부여됩니다.</p></div>
</div><p class="note">협회 시험의 응시자격과 삼성생명 GFC의 모집·위촉 기준은 구분하여 확인해야 합니다.</p></div></section>

<section class="sec"><div class="wrap"><div class="sec-head"><span class="eyebrow">GTC 교육</span><h2>기초부터 법인 과제까지, <span class="c-blue">단계별로</span> 배웁니다</h2><p>입문 과정과 지역단·연수소 교육, GTC I~IV 과정으로 단계별 활동을 준비합니다.</p></div>
<ol class="gtcflow">
<li><span class="gn">I</span><span class="ge">GTC I · FOUNDATION</span><h3>기초</h3><p>판매자격 취득, 판매 프로세스 이해, 시스템 체득</p></li>
<li><span class="gn">II</span><span class="ge">GTC II · CUSTOMER</span><h3>고객 이해</h3><p>고객발굴 및 니즈환기, 보장분석 및 상품제안, 주력상품의 이해</p></li>
<li><span class="gn">III</span><span class="ge">GTC III · EXPERTISE</span><h3>직무 심화</h3><p>퇴직금 플랜, 정관 컨설팅, 배당 컨설팅</p></li>
<li class="last"><span class="gn">IV</span><span class="ge">GTC IV · CORPORATE</span><h3>법인 과제</h3><p>법인 전환, 법인절세전략, 기업승계</p></li>
</ol></div></section>

<section class="sec" style="padding-top:0"><div class="wrap"><div class="sec-head"><h2>상담과 영업 활동을 돕는 <span class="c-blue">기반</span></h2></div>
<div class="grid">
<div class="card lite" data-en="DATA &amp; REPORTS"><h3>기업을 이해하는 자료</h3><p>기업 검색, 기업보장설계 프로그램, 기업분석보고서</p></div>
<div class="card lite" data-en="MOBILE SUPPORT"><h3>모바일 영업지원</h3><p>사랑ON을 통한 고객·보유계약 조회와 설계·청약 업무 지원</p></div>
<div class="card lite" data-en="TRAINING"><h3>교육 · 조직 지원</h3><p>지역단·연수소 교육과 전문 과정 (CSA 지원 등 일부 제도는 별도 선발 기준)</p></div>
</div><p class="note">활동 지원은 제도별 적용 대상과 회사 기준에 따라 달라집니다. 전문 교육을 이수하는 것만으로 별도 전문자격이 부여되는 것은 아닙니다.</p></div></section>

<section class="sec sec-tint"><div class="wrap"><div class="sec-head"><h2>결정하기 전에 확인할 <span class="c-blue">네 가지</span></h2></div>
<div class="grid grid-2">
<div class="card bgimg al" style="--img:url(../img/c1.jpg)"><h3>모집 형태 · 계약</h3><p>삼성생명 임직원 채용이 아닌 위촉 컨설턴트 모집입니다.</p><ul class="chk"><li>위촉 컨설턴트 모집</li><li>임직원 채용 아님</li><li>위촉 계약 내용 확인</li><li>활동 조건 확인</li></ul></div>
<div class="card bgimg al" style="--img:url(../img/c2.jpg)"><h3>자격 · 등록</h3><p>본인에게 적용되는 자격과 필요한 절차를 확인합니다.</p><ul class="chk"><li>지원 가능 여부 확인</li><li>시험·교육·등록 절차</li><li>제출서류 준비</li><li>자격 범위 내 상품별 활동</li></ul></div>
<div class="card bgimg al" style="--img:url(../img/c3.jpg)"><h3>활동 지원 제도</h3><p>자격요건을 충족하면 다양한 지원을 받을 수 있습니다.</p><ul class="chk"><li>자격요건 충족 시 지원</li><li>학자금 · 건강검진 · 경조</li><li>장기 활동 지원</li><li>지원금 환수 없음</li></ul></div>
<div class="card bgimg al" style="--img:url(../img/c4.jpg)"><h3>활동 장소 · 방식</h3><p>가까운 곳에서 자율적으로 활동합니다.</p><ul class="chk"><li>거주지 인근 지역단 배정</li><li>지역단 소속 활동</li><li>자율 출퇴근</li><li>활동 일정 자율 관리</li></ul></div>
</div><p class="note">세부 모집·위촉 조건은 지원 시점의 안내를 확인해 주세요.</p></div></section>
'''+CTA)

# ---------------- business
page('business.html',f'비즈니스 모델 | {T}','기업재무·퇴직연금·CEO·개인보장, GFC의 4대 컨설팅 영역을 소개합니다.','''
<section class="phero has-img" style="background-image:url(assets/img/bizhero.jpg)"><div class="wrap"><span class="eyebrow">비즈니스 모델</span><h1>기업의 오늘을 이해하고,<br>내일을 함께 설계합니다</h1>
<p class="two">GFC는 기업과 CEO, 임직원의 상황을 함께 살피고 필요한 과제를 정리합니다.<br class="pc"> 기업재무, 퇴직연금, CEO Plan, 개인보장 등 다양한 영역을 연결해 맞춤형 컨설팅을 설계합니다.</p></div></section>

<section class="sec"><div class="wrap"><div class="grid">
<div class="card lite" data-en="UNDERSTAND"><h3>기업의 상황을 함께 살핍니다</h3><p>기업·CEO·임직원의 현재 과제와 준비 방향을 확인합니다.</p></div>
<div class="card lite" data-en="CONNECT"><h3>필요한 영역을 연결합니다</h3><p>기업재무, 퇴직연금, CEO Plan, 개인보장 영역을 종합적으로 검토합니다.</p></div>
<div class="card lite" data-en="SUPPORT"><h3>활동 과정을 지원합니다</h3><p>기업 정보, 모바일 업무지원, 분석 자료를 활용할 수 있습니다.</p></div>
</div></div></section>

<section class="sec sec-tint"><div class="wrap"><div class="sec-head"><h2>기업의 과제를 함께 풀어가는 <span class="c-blue">네 가지 컨설팅 영역</span></h2></div>
<div class="grid grid-2">
<div class="card bgimg al" style="--img:url(../img/b1.jpg)"><h3>기업재무 컨설팅</h3><p>기업 운영 과정에서 검토할 수 있는 보장과 재무 관련 과제를 살펴봅니다.</p><ul class="chk"><li>산재사고 대비</li><li>민사소송 비용</li><li>유족 합의금 마련</li><li>경영진 리스크 검토</li></ul></div>
<div class="card bgimg al" style="--img:url(../img/b2.jpg)"><h3>퇴직연금 컨설팅</h3><p>퇴직연금과 임직원의 안정적인 직장생활을 위한 준비 방향을 함께 검토합니다.</p><ul class="chk"><li>근퇴법 준수</li><li>회사의 책임</li><li>종업원 Loyalty</li><li>DB/DC/IRP 운용</li></ul></div>
<div class="card bgimg al" style="--img:url(../img/b3.jpg)"><h3>CEO 컨설팅</h3><p>CEO와 핵심 인력의 역할, 보상, 기업 운영의 연속성을 고려합니다.</p><ul class="chk"><li>핵심인재 보호</li><li>임원 보상</li><li>경영권 방어</li><li>회사 리스크 대비</li></ul></div>
<div class="card bgimg al" style="--img:url(../img/b4.jpg)"><h3>개인보장 컨설팅</h3><p>CEO·임직원·가족의 보장과 재무 준비 과제를 함께 살펴봅니다.</p><ul class="chk"><li>가족보장</li><li>상속·증여 재원</li><li>가업승계</li><li>종업원 보장</li></ul></div>
</div></div></section>

<section class="sec"><div class="wrap"><div class="sec-head"><h2>기업의 상황을 이해하는 것에서 <span class="c-blue">컨설팅</span>은 시작됩니다</h2><p>기업의 과제는 하나가 아니라 서로 연결되어 있습니다. 기업의 운영 환경과 구성원의 변화에 따라 검토해야 할 주제도 달라지며,<br class="pc"> GFC는 개별 주제를 나열하기보다 현재 상황에 맞는 우선순위를 함께 정리합니다.</p></div>
<div class="steps biz">
<div class="step"><h3>기업 현황 이해</h3><p>기업, CEO, 임직원의 현재 상황과 검토가 필요한 주제를 함께 살펴봅니다.</p></div>
<div class="step"><h3>우선 과제 설정</h3><p>보장, 퇴직연금, CEO 관련 준비, 개인보장 등 현재 우선순위를 정리합니다.</p></div>
<div class="step"><h3>맞춤 컨설팅 설계</h3><p>각 영역을 기업의 상황에 맞춰 연결해 제안 방향을 설계합니다.</p></div>
<div class="step"><h3>지속적인 관리</h3><p>기업과 구성원의 변화에 따라 필요한 상담과 관리 방향을 이어갑니다.</p></div>
</div></div></section>

<section class="sec sec-tint"><div class="wrap"><div class="sec-head"><h2>컨설팅 활동을 뒷받침하는 <span class="c-blue">영업지원 환경</span></h2></div>
<div class="grid">
<div class="card bgimg" style="--img:url(../img/sup1.jpg)"><h3>기업 정보 탐색</h3><p>CRETOP / KISLINE을 활용해 기업 정보를 확인하고 상담 준비에 활용할 수 있습니다.</p></div>
<div class="card bgimg" style="--img:url(../img/sup2.jpg)"><h3>모바일 업무지원</h3><p>사랑ON을 통해 고객·계약 조회와 설계·청약 관련 업무를 지원합니다.</p></div>
<div class="card bgimg" style="--img:url(../img/sup3.jpg)"><h3>기업분석보고서</h3><p>급여, 퇴직금, 가업승계, 배당 등 기업의 주요 주제를 정리하는 보고서 서비스를 활용할 수 있습니다.</p></div>
</div></div></section>
'''+CTA)

# ---------------- compensation
page('compensation.html',f'보상 &amp; 비전 | {T}','삼성생명 GFC의 소득체계, 신인 수수료 예시, 활동지원제도를 안내합니다.','''
<section class="phero has-img" style="background-image:url(assets/img/sedan.jpg)"><div class="wrap"><span class="eyebrow">보상 &amp; 비전</span><h1>The Master<br>프로로서의 성공, 그 이상의 자부심</h1>
<p>본인의 의지와 노력 여하에 따라 상한선 없는 수수료를 받게 됩니다. 단, 위촉초기에는 활동비를 지급해서 활동에 집중할 수 있는 시간을 확보해 줍니다.</p></div></section>

<section class="sec"><div class="wrap"><div class="steps comp">
<div class="step" data-en="EARLY STAGE"><span class="snum">STEP 1</span><h3>활동 초기</h3><p>위촉초기 활동비 지급</p></div>
<div class="sarrow" aria-hidden="true"><svg viewBox="0 0 40 40"><path d="M6 20 H30 M20 9 L32 20 L20 31" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
<div class="step" data-en="FOCUS"><span class="snum">STEP 2</span><h3>활동 과정</h3><p>활동에 집중할 수 있는 시간 확보</p></div>
<div class="sarrow" aria-hidden="true"><svg viewBox="0 0 40 40"><path d="M6 20 H30 M20 9 L32 20 L20 31" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
<div class="step" data-en="GROWTH &amp; REWARD"><span class="snum">STEP 3</span><h3>성장과 보상</h3><p>본인의 의지와 노력 여하에 따라 상한선 없는 수수료</p></div>
</div></div></section>

<section class="sec" style="padding-top:0"><div class="wrap"><div class="sec-head"><h2>GFC <span class="c-blue">소득체계</span></h2></div>
<div class="grid">
<div class="card line"><span class="lbl">전체 GFC 월평균 과세표준</span><strong class="big">508만원</strong></div>
<div class="card line"><span class="lbl">1년 이상 활동 GFC 월평균 과세표준</span><strong class="big">716만원</strong></div>
<div class="card blue"><span class="lbl">1년 이상 활동 GFC 상위 30%</span><strong class="big">1,565만원</strong></div>
</div><p class="note">※ GFC사업부 (2025년 월평균, 2026년 2월 근무 GFC 대상)</p></div></section>

<section class="sec sec-tint"><div class="wrap"><div class="sec-head"><h2>신인 GFC <span class="c-blue">2년간 수수료 예시</span></h2></div>
<div class="grid grid-2">
<div class="fee a"><div class="fee-l"><span class="fee-tag">환산 30만원 시</span><strong class="fee-avg">월평균 282<small>만원</small></strong>
<div class="bars"><div class="bar"><b style="height:36%"><i>257만원</i></b><span>1차년도</span></div><div class="rise"><span class="rise-k">1차년도 대비</span><strong>+47만원</strong><em>▲ 18% UP</em></div><div class="bar"><b class="up" style="height:74%"><i>304만원</i></b><span>2차년도</span></div></div></div></div>
<div class="fee b"><div class="fee-l"><span class="fee-tag">환산 50만원 시</span><strong class="fee-avg">월평균 482<small>만원</small></strong>
<div class="bars"><div class="bar"><b style="height:36%"><i>403만원</i></b><span>1차년도</span></div><div class="rise"><span class="rise-k">1차년도 대비</span><strong>+147만원</strong><em>▲ 36% UP</em></div><div class="bar"><b class="up" style="height:96%"><i>550만원</i></b><span>2차년도</span></div></div></div></div>
</div><p class="note">※ 단순 참고 목적 예시로, 실제 소득과 상이할 수 있습니다. 수수료는 회사 사정에 따라 변경될 수 있습니다.</p></div></section>
<script src="assets/js/fee.js?v=1"></script>

<section class="sec"><div class="wrap"><div class="sec-head"><h2>다양한 <span class="c-blue">활동지원제도</span></h2></div>
<div class="grid g5">
<div class="card bgimg al" style="--img:url(../img/w1.jpg)"><h3>학자금</h3><p>13차월 이상 근속 및 150만 Club 이상 시 자녀 1명, 대학생 연 140만원</p></div>
<div class="card bgimg al" style="--img:url(../img/w2.jpg)"><h3>FC몰 포인트</h3><p>13차월 이상 및 30만 Club 이상 시 제휴사에서 활용 가능한 포인트 제공</p></div>
<div class="card bgimg al" style="--img:url(../img/w3.jpg)"><h3>명절 선물</h3><p>설, 추석 기념선물 이용 가능 포인트 지급</p></div>
<div class="card bgimg al" style="--img:url(../img/w4.jpg)"><h3>경조비</h3><p>가족 결혼, 사망 시 경조비 및 화환, 상조물품 지원 (전 GFC)</p></div>
<div class="card bgimg al" style="--img:url(../img/w5.jpg)"><h3>장기활동 축하금</h3><p>위촉 10/15/20/25/30/40년차 20~200만원</p></div>
</div></div></section>
'''+CTA)

# ---------------- success
stories=[('한OO GFC','S은행 지점장 출신','1999년 5월 위촉 · 연도상 17회 수상','맞춤 시장 발굴, Trend에 맞는 영업방법 제시, 협회회원 대상 세미나 마케팅, 문화활동 연계 및 ROTC 활용 영업','금융기관 시절 자원이 큰 도움'),
('김OO GFC','육군대령 전역','2011년 7월 위촉 · 연도상 5회 수상','국방대학교 교수, 지인소개 및 제조업 개척영업','신의 한 수 GFC, 인생의 2막을 멋지게 장식 중이다.'),
('맹OO GFC','GFC로 사회생활 시작','1993년 3월 위촉 · 연도상 30회 연속 수상','23~25년 삼성생명 최고영예 플래티넘 수상, 고졸로 인맥은 적었으나 컨설팅영업을 통해 시장개척','GFC가 된 것은, 제 인생 최고의 선택이었습니다.'),
('김OO GFC','S은행 IT직군 출신','2001년 4월 위촉 · 연도상 18회 수상','시장 개척을 통한 고객 발굴','오랜 시간 안정적인 성공을 꿈꾸려면, 같이 하고 함께 성장해야 한다!')]
sc=''.join(f'<div class="card bgimg story" style="--img:url(../img/s{i}.jpg)"><h3>{n} <small>({b})</small></h3><span class="lbl">{m}</span><p>{d}</p><p class="quote">“{q}”</p></div>' for i,(n,b,m,d,q) in enumerate(stories,1))
page('success.html',f'성공스토리 | {T}','다양한 경력에서 출발한 선배 GFC들의 성공 사례와 커리어 패스.','''
<section class="phero has-img" style="background-image:url(assets/img/succh.jpg)"><div class="wrap"><span class="eyebrow">성공스토리</span><h1>The Owner<br>당신의 선택이 곧 비전이 됩니다</h1>
<p>미래를 주도하는 법인 컨설팅 동반자. 기업의 성공적인 경영과 행복을 이어주는 든든한 GFC, 당신이 바로 성공신화의 주인공입니다.</p></div></section>

<section class="sec"><div class="wrap"><div class="sec-head"><h2>GFC <span class="c-blue">커리어 패스</span></h2><p class="one">삼성생명 GFC에게는 영업 성과를 바탕으로 고소득을 목표로 하는 길과, 일정 과정을 거쳐 관리자로 전환하는 길이 있습니다.</p></div>
<div class="grid grid-2">
<div class="card cpath" data-en="PRO GFC"><h3>고소득의 길 (영업 전문 경로)</h3><p>Club(30만 ~ 150만), 명인, 프레스티지, 명예임원으로 이어지는 영업 성과와 전문성 중심의 경로입니다.</p><div class="stairs"><ol><li class="s1"><span class="st-n">STEP 1</span><b>Club</b></li><li class="s2"><span class="st-n">STEP 2</span><b>명인</b></li><li class="s3"><span class="st-n">STEP 3</span><b>프레스티지</b></li><li class="s4"><span class="st-n">STEP 4</span><b>명예임원</b></li></ol></div></div>
<div class="card cpath" data-en="MANAGER"><h3>관리자의 길 (관리자 전환 경로)</h3><p>일반 GFC에서 CM, CA(컨설턴트)를 거쳐 지점장·지역단장으로 전환하는 경로이며, 삼성생명 계약직 직원 전환이 가능합니다.</p><div class="stairs"><ol><li class="s1"><span class="st-n">STEP 1</span><b>CM</b></li><li class="s2"><span class="st-n">STEP 2</span><b>CA</b></li><li class="s3"><span class="st-n">STEP 3</span><b>지점장</b></li><li class="s4"><span class="st-n">STEP 4</span><b>지역단장</b></li></ol></div></div>
</div></div></section>

<section class="sec sec-tint"><div class="wrap"><div class="sec-head"><h2>각자의 경험이 기업 컨설팅의 <span class="c-blue">전문성</span>으로 이어집니다</h2></div>
<div class="grid g4">'''+sc+'''</div></div></section>
'''+CTA)

def edu_block(E):
    r=''
    for i,(a,a2,d,d2,items) in enumerate(E['rows'],1):
        r+=f'<div class="edu-row"><div class="edu-no">{i:02d}</div><div class="edu-what"><h3>{a}</h3>'+(f'<span class="edu-sub">{a2}</span>' if a2 else '')+f'</div><div class="edu-when"><strong>{d}</strong>'+(f'<span>{d2}</span>' if d2 else '')+'</div><ul class="edu-items">'+''.join(f'<li>{x}</li>' for x in items)+'</ul></div>'
    etc=''.join(f'<div class="edu-etc"><b>{k}</b><p>{v}</p></div>' for k,v in E['etc'])
    return f'''<div class="edu-top"><span class="edu-period">{E['period']}</span><span class="edu-pnote">※ 해당 월에 따라 시기가 조율될 수 있습니다.</span></div><div class="edu-list">{r}</div>
<h3 class="edu-h">기타 과정</h3><div class="edu-etcs">{etc}</div>'''
def edu_html():
    notes=''.join(f'<li>{x}</li>' for x in EDU['notes'])
    nxt=''.join(f'''<div class="edu-next"><div class="sec-head"><span class="eyebrow">NEXT SCHEDULE</span><h2>{E['title'].replace("GFC",'<span class="c-blue">GFC</span>',1)}</h2><p>{E['org']} · {E['updated']}</p></div>{edu_block(E)}</div>''' for E in EDU_NEXT)
    return f'''<section class="phero has-img" style="background-image:url(assets/img/eduh.jpg)"><div class="wrap"><span class="eyebrow">교육일정</span><h1>GFC 입문과정 교육일정</h1>
<p>{EDU['org']}</p></div></section>
<section class="sec"><div class="wrap">
<div class="sec-head"><span class="eyebrow">EDUCATION SCHEDULE</span><h2>{EDU['title'].replace("GFC",'<span class="c-blue">GFC</span>',1)}</h2><p>{EDU['org']} · {EDU['updated']}</p></div>
{edu_block(EDU)}
{nxt}
<ul class="edu-notes">{notes}</ul>
<div class="btns" style="justify-content:center;margin-top:28px"><a class="btn btn-primary" href="apply.html?type=consult">교육 입과 상담 신청</a><a class="btn btn-line" href="briefing.html">직무설명회 보기</a></div>
</div></section>'''
page('education.html',f"교육일정 | {T}",'삼성생명 GFC 입문과정 교육일정 안내.',edu_html()+CTA)

# ---------------- briefing
page('briefing.html',f'직무설명회 | {T}','삼성생명 GFC 직무설명회 일정 안내 및 참가 신청.','''
<section class="phero has-img" style="background-image:url(assets/img/hotel_screen.jpg)"><div class="wrap"><span class="eyebrow">직무설명회</span><h1>직무 설명회 신청</h1>
<p>삼성생명 GFC의 비전과 성공 스토리를 직접 확인하세요. 현직 전문가들의 생생한 경험담과 구체적인 직무 정보를 공유합니다.</p></div></section>
<section class="sec"><div class="wrap"><div class="grid grid-2" style="align-items:start">
<div class="evs">
<article class="ev ev-12"><div class="ev-top"><div class="ev-date"><small>1월</small><b>12</b><small>화요일</small></div><div class="ev-hd"><h3>삼성생명 GFC 직무설명회</h3><p>삼성생명 둔산사옥 25층</p></div></div>
<dl class="ev-dl vC"><div class="r1"><i class="ev-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 2.8v4M16 2.8v4"/></svg></i><dt>일시</dt><dd><span class="dt2"><b class="nw d"><em>날짜</em>1월 12일(화)</b><b class="nw"><em>시간</em>11:00 – 13:00</b></span></dd></div><div class="r2"><i class="ev-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21.2s7-6.3 7-11.4a7 7 0 1 0-14 0c0 5.1 7 11.4 7 11.4z"/><circle cx="12" cy="9.8" r="2.6"/></svg></i><dt>장소</dt><dd><b>삼성생명 둔산사옥 25층</b></dd></div><div class="r3"><i class="ev-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="7.6" r="4"/><path d="M4.5 20.5c.6-4.2 3.6-6.4 7.500-6.400s6.900 2.200 7.500 6.400"/></svg></i><dt>강의</dt><dd><b>이종문</b> <small>조직담당</small></dd></div><div class="r4"><i class="ev-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6.200 3.500h3l1.600 4.300-2.100 1.600a12.500 12.500 0 0 0 5.900 5.900l1.600-2.100 4.300 1.600v3a2.200 2.200 0 0 1-2.400 2.200C10.600 19.400 4.600 13.400 4 5.900A2.200 2.200 0 0 1 6.200 3.500z"/></svg></i><dt>문의</dt><dd><b class="nw"><a data-s="briefing-phone-link"></a></b></dd></div></dl>
<a class="ev-go b4" href="#apply-briefing" onclick="document.getElementById('ev1').checked=true"><span>1월 12일 설명회 신청하기</span><i><u>신청</u><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></i></a></article>
<article class="ev ev-26"><div class="ev-top"><div class="ev-date"><small>1월</small><b>26</b><small>화요일</small></div><div class="ev-hd"><h3>삼성생명 GFC 직무설명회</h3><p>롯데호텔 씨까페</p></div></div>
<dl class="ev-dl vC"><div class="r1"><i class="ev-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 2.8v4M16 2.8v4"/></svg></i><dt>일시</dt><dd><span class="dt2"><b class="nw d"><em>날짜</em>1월 26일(화)</b><b class="nw"><em>시간</em>11:00 – 13:00</b></span></dd></div><div class="r2"><i class="ev-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21.2s7-6.3 7-11.4a7 7 0 1 0-14 0c0 5.1 7 11.4 7 11.4z"/><circle cx="12" cy="9.8" r="2.6"/></svg></i><dt>장소</dt><dd><b>롯데호텔 씨까페</b></dd></div><div class="r3"><i class="ev-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="7.6" r="4"/><path d="M4.5 20.5c.6-4.2 3.6-6.4 7.500-6.400s6.900 2.200 7.500 6.400"/></svg></i><dt>강의</dt><dd><b>조민근</b> <small>지점장</small></dd></div><div class="r4"><i class="ev-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6.200 3.500h3l1.600 4.300-2.100 1.600a12.500 12.500 0 0 0 5.900 5.900l1.600-2.100 4.300 1.600v3a2.200 2.200 0 0 1-2.400 2.200C10.600 19.400 4.600 13.400 4 5.900A2.200 2.200 0 0 1 6.200 3.500z"/></svg></i><dt>문의</dt><dd><b class="nw"><a data-s="briefing-phone-link"></a></b></dd></div></dl>
<a class="ev-go b4" href="#apply-briefing" onclick="document.getElementById('ev2').checked=true"><span>1월 26일 설명회 신청하기</span><i><u>신청</u><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></i></a></article>
</div>
<form id="apply-briefing" class="form paper" data-form="직무설명회 신청"><div class="paper-head"><img src="assets/img/logo-sfn-black.png" alt="Samsung Financial Networks"></div><h3 class="paper-title">직무설명회 참가 신청서</h3><p class="paper-sub">참석하실 일정을 선택해 주세요</p>
<div class="row"><label>이름<input name="이름" required autocomplete="name"></label><label>연락처<input name="연락처" type="tel" required placeholder="010-0000-0000" autocomplete="tel"></label></div>
<fieldset class="evpick"><legend>참석 일정 선택</legend><label class="evopt"><input type="radio" name="참석 일정" id="ev1" value="1월 12일(화) 11:00 삼성생명 둔산사옥 25층" required><span><b>1월 12일(화) 11:00</b><small>삼성생명 둔산사옥 25층</small></span></label><label class="evopt"><input type="radio" name="참석 일정" id="ev2" value="1월 26일(화) 11:00 롯데호텔 씨까페" required><span><b>1월 26일(화) 11:00</b><small>롯데호텔 씨까페</small></span></label><label class="evopt evnext"><input type="radio" name="참석 일정" id="ev3" value="다음 일정 안내 희망" required><span><b>다음 일정 안내 희망</b><small>새 일정이 나오면 알려 드립니다</small></span></label></fieldset><div class="row"><label>참석 인원<select name="참석인원"><option>1명</option><option>2명</option><option>3명 이상</option></select></label><label>현재 직업 (선택)<input name="현재직업" placeholder="예: 금융권, 영업직"></label></div><label>문의 사항 (선택)<textarea name="문의사항" rows="4" placeholder="궁금한 점을 적어 주세요."></textarea></label>
<label class="agree"><input type="checkbox" required> <span>개인정보 수집·이용에 동의합니다. (이름, 연락처 / 설명회 안내 목적 / 안내 완료 후 1년 보관) <a href="privacy.html" target="_blank">자세히</a></span></label>
<button class="btn btn-primary" type="submit">설명회 참가 신청</button><div class="form-msg"></div>
</form></div></div></section>
'''+CTA)

# ---------------- apply
page('apply.html',f'지원하기 | {T}','삼성생명 GFC 위촉 컨설턴트 모집 지원 및 상담 신청.','''
<section class="phero has-img" style="background-image:url(assets/img/apph.jpg)"><div class="wrap"><span class="eyebrow">지원하기</span><h1>GFC 모집 지원 신청</h1>
<p>금융전문가로의 새로운 시작, 망설이지 말고 도전하세요. 이름과 연락처 등 간단한 정보를 남겨 주시면 모집 담당자가 지원 절차를 안내해 드립니다.</p>
<p style="font-size:15px">지원 전에 <a href="recruit.html">모집요강</a>과 <a href="faq.html">자주 묻는 질문</a>을 확인해 보세요.<br>직접 설명을 듣고 싶다면 <a href="briefing.html">직무설명회</a>에 참석하실 수 있습니다.</p></div></section>
<section class="sec"><div class="wrap"><div class="grid grid-2" style="align-items:start">
<form class="form" data-form="지원·상담 신청">
<label>신청 구분<select name="구분" id="apply-type"><option value="지원">GFC 지원</option><option value="상담">상담 신청</option><option value="설명회">직무설명회 참석</option></select></label>
<label>희망 상담 지역<select name="희망지역" id="apply-region"><option value="">대전 (기본)</option><option>서울 지역단</option><option>삼성 지역단</option><option>강남 지역단</option><option>서초 지역단</option><option>경인 지역단</option><option>경기 지역단</option><option>충청 지역단</option><option>부산 지역단</option><option>대구 지역단</option><option>호남 지역단</option></select></label>
<div class="row"><label>이름<input name="이름" required autocomplete="name"></label><label>연락처<input name="연락처" type="tel" required placeholder="010-0000-0000" autocomplete="tel"></label></div>
<div class="row"><label>연령대<select name="연령대"><option value="">선택</option><option>40대</option><option>50대</option><option>60대 이상</option></select></label><label>희망 연락 시간<select name="연락시간"><option>언제든 가능</option><option>오전</option><option>오후</option><option>저녁</option></select></label></div>
<label>주요 경력 / 문의 내용 (선택)<textarea name="문의내용" rows="4" placeholder="예) 은행 15년 근무, 퇴직 후 새로운 커리어를 찾고 있습니다."></textarea></label>
<label class="agree"><input type="checkbox" required> <span>개인정보 수집·이용에 동의합니다. (이름, 연락처, 연령대, 문의내용 / 모집 상담 목적 / 상담 완료 후 1년 보관) <a href="privacy.html" target="_blank">자세히</a></span></label>
<button class="btn btn-primary" type="submit">신청하기</button><div class="form-msg"></div>
</form>
<div class="mgr-col"><div class="bizcard"><span class="bc-tag">모집 담당자</span>
<div class="bc-left"><img class="bc-logo" src="assets/img/logo-sfn.png" alt="Samsung Financial Networks"><img class="bc-mdrt" src="assets/img/mdrt.png" alt="MDRT Member" data-mdrt></div>
<div class="bc-right"><div class="bc-nm"><strong class="bc-name"><span data-s="manager"></span></strong><span class="bc-title" data-s="managerTitle"></span></div><span class="bc-org" data-s="orgUnit"></span><span class="bc-spec" data-s="specialty" data-spec></span>
<b class="bc-co">삼성생명</b><span class="bc-addr"><span data-s="zip"></span> <span data-s="address"></span></span>
<span class="bc-tel" data-office>T <span data-s="officeTel"></span><span data-fax> &nbsp;F <span data-s="fax"></span></span></span><span class="bc-mobrow"><em>Mobile</em> <a class="bc-mobile" data-s="phone-link"></a></span><span class="bc-mailrow"><em>E-mail</em> <a class="bc-mail" data-s="email-link"></a></span></div></div><figure class="mgr-ph"><img src="assets/img/mgr.jpg" alt="모집 담당자 사진"><figcaption><b><span data-s="manager"></span> <small data-s="managerTitle"></small></b></figcaption></figure></div>
</div></div></section>
<script>(function(){var t=new URLSearchParams(location.search).get('type');var s=document.getElementById('apply-type');if(t==='consult')s.value='상담';if(t==='briefing')s.value='설명회';var r=new URLSearchParams(location.search).get('region');if(r){document.getElementById('apply-region').value=r+' 지역단';}})();</script>
''')

# ---------------- faq
faqs=open(os.path.join(os.path.dirname(__file__),'faq.txt')).read().strip().split('\n\n')
items=''
for blk in faqs:
    q,a=blk.split('\n',1)
    items+=f'<details><summary>{q}</summary><div class="a">{a}</div></details>\n'
page('faq.html',f'자주 묻는 질문 | {T}','삼성생명 GFC 지원 전에 가장 많이 묻는 질문과 답변.','''
<section class="phero has-img" style="background-image:url(assets/img/faqh.jpg)"><div class="wrap"><span class="eyebrow">FAQ</span><h1>자주 묻는 질문</h1><p>삼성생명 GFC 지원 전에 가장 많이 묻는 질문과 답변입니다.</p></div></section>
<section class="sec"><div class="wrap faq">'''+items+'''<p class="note">더 궁금한 점은 <a href="apply.html?type=consult">상담 신청</a>으로 문의해 주세요.</p></div></section>
'''+CTA)

# ---------------- privacy
page('privacy.html',f'개인정보 처리방침 | {T}','개인정보 처리방침','''
<section class="phero"><div class="wrap"><h1>개인정보 처리방침</h1></div></section>
<section class="sec"><div class="wrap" style="max-width:860px;display:flex;flex-direction:column;gap:20px">
<p>본 사이트는 삼성생명 GFC 위촉 컨설턴트 모집 안내를 위해 운영되며, 지원·상담 신청 시 아래와 같이 개인정보를 처리합니다.</p>
<h3>1. 수집 항목</h3><p>이름, 연락처, 연령대, 희망 연락 시간, 문의 내용(선택)</p>
<h3>2. 수집 목적</h3><p>GFC 모집 지원 및 상담, 직무설명회 안내</p>
<h3>3. 보유 기간</h3><p>상담 완료 후 1년간 보관 후 지체 없이 파기합니다. 본인이 삭제를 요청하면 즉시 파기합니다.</p>
<h3>4. 제3자 제공</h3><p>수집한 개인정보는 모집 담당자 외 제3자에게 제공하지 않습니다. 신청서는 이메일 전송 서비스를 통해 모집 담당자에게 전달됩니다.</p>
<h3>5. 동의 거부 권리</h3><p>개인정보 수집·이용에 동의하지 않을 수 있으며, 이 경우 온라인 신청이 제한됩니다. 전화로도 상담하실 수 있습니다.</p>
<h3>6. 개인정보 보호 책임자</h3><p><span data-s="branch"></span> <span data-s="manager"></span> <span data-s="managerTitle"></span> · <a data-s="phone-link"></a> · <a data-s="email-link"></a></p>
</div></section>''')
print('built')

# ---------------- robots.txt / sitemap.xml
_today=time.strftime('%Y-%m-%d')
_pri={'index.html':'1.0','recruit.html':'0.9','apply.html':'0.9','briefing.html':'0.8','privacy.html':'0.3'}
_urls=''.join(f"  <url><loc>{SITE}/{'' if f=='index.html' else f}</loc><lastmod>{_today}</lastmod><priority>{_pri.get(f,'0.7')}</priority></url>\n" for f in PAGES)
open(os.path.join(OUT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+_urls+'</urlset>\n')
open(os.path.join(OUT,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\nDisallow: /_gen/\n\nSitemap: {SITE}/sitemap.xml\n')

_c=open(_css).read()
_c=re.sub(r'(img/[A-Za-z0-9_\-]+\.(?:jpg|png|svg))(\?v=\d+)?\)',lambda m:m.group(1)+'?v='+IMGV+')',_c)
open(_css,'w').write(_c)
