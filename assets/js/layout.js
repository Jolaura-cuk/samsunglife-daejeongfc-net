(function () {
  var S = window.SITE;
  var path = location.pathname.split('/').pop() || 'index.html';
  var menu = [
    ['about.html', 'GFC 소개'],
    ['recruit.html', '모집요강'],
    ['business.html', '비즈니스 모델'],
    ['compensation.html', '보상 & 비전'],
    ['success.html', '성공스토리'],
    ['briefing.html', '직무설명회'],
    ['education.html', '교육일정'],
    ['faq.html', '자주 묻는 질문']
  ];
  var links = menu.map(function (m) {
    return '<a href="' + m[0] + '"' + (path === m[0] ? ' class="on"' : '') + '>' + m[1] + '</a>';
  }).join('');
  var header = document.getElementById('site-header');
  if (header) {
    header.innerHTML =
      '<div class="wrap hd">' +
      '<a class="logo" href="index.html"><img src="assets/img/logo-sfn-black.png" alt="Samsung Financial Networks"><span class="logo-div"></span><b>삼성생명 GFC</b></a>' +
      '<nav class="gnb">' + links + '<a class="btn-apply" href="apply.html">지원하기</a></nav>' +
      '</div>';
  }
  var footer = document.getElementById('site-footer');
  if (footer) {
    footer.innerHTML =
      '<div class="wrap ft">' +
      '<div><img class="ft-logo" src="assets/img/logo-sfn-black.png" alt="Samsung Financial Networks"><strong>' + S.branch + ' · ' + S.manager + ' ' + S.managerTitle + '</strong>' +
      '<p class="ft-addr">' + S.zip + ' ' + S.address + '</p>' +
      '<p class="ft-tel">Tel <a href="tel:' + S.phone + '">' + S.phone + '</a> · E-mail <a href="mailto:' + S.email + '">' + S.email + '</a></p>' +
      '<p class="ft-notice">삼성생명 GFC(기업재무컨설턴트) 모집을 위한 웹사이트이며, 삼성생명 임직원 채용과는 무관합니다.</p><p class="ft-copy">© 2026 삼성생명 GFC. All rights reserved. · Design © Laura J.</p></div>' +
      '<div class="ft-links"><a href="privacy.html">개인정보 처리방침</a><a href="faq.html">FAQ</a></div>' +
      '</div>';
  }
  var cta = document.getElementById('quick-call');
  if (cta) {
    cta.innerHTML = '<a href="tel:' + S.phone + '">전화 상담</a><a href="apply.html?type=consult" class="gold">상담 신청</a>';
  }
  if (!S.mdrt) document.querySelectorAll('[data-mdrt]').forEach(function (e) { e.remove(); });
  if (!S.fax) document.querySelectorAll('[data-fax]').forEach(function (e) { e.remove(); });
  if (!S.specialty) document.querySelectorAll('[data-spec]').forEach(function (e) { e.remove(); });
  if (!S.officeTel) document.querySelectorAll('[data-office]').forEach(function (e) { e.remove(); });
  document.querySelectorAll('[data-s]').forEach(function (el) {
    var k = el.getAttribute('data-s');
    if (k === 'phone-link') { el.href = 'tel:' + S.phone; el.textContent = S.phone; }
    else if (k === 'briefing-phone-link') { el.href = 'tel:' + S.briefingPhone; el.textContent = S.briefingPhone; }
    else if (k === 'email-link') { el.href = 'mailto:' + S.email; el.textContent = S.email; }
    else el.textContent = S[k];
  });
})();

/* 신청서 전송: config.js 의 formKey(Web3Forms) 계정 메일(formEmail)로 갑니다 */
(function () {
  var S = window.SITE;
  document.querySelectorAll('form[data-form]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = f.querySelector('.form-msg'), btn = f.querySelector('button[type=submit]');
      /* 메일에 홈페이지 화면 그대로(항목명 = 화면 라벨, 값 = 화면에 보이는 선택지) 표시 */
      var data = {}, kind = f.getAttribute('data-form');
      if (!f.querySelector('#apply-type')) data['신청 구분'] = kind;
      f.querySelectorAll('input[name], select[name], textarea[name]').forEach(function (el) {
        if (el.type === 'checkbox' || el.type === 'hidden' || (el.type === 'radio' && !el.checked)) return;
        var lb = el.closest('label'), key = el.name;
        if (lb && lb.firstChild && lb.firstChild.nodeType === 3) key = lb.firstChild.textContent.replace(/\(선택\)/g, '').trim() || key;
        var val = el.tagName === 'SELECT' ? (el.selectedOptions[0] ? el.selectedOptions[0].text : '') : el.value;
        if (el.id === 'apply-type') kind = val;
        data[key] = (val || '').trim() || '(미입력)';
      });
      data['개인정보 동의'] = '동의함';
      data.access_key = S.formKey;
      data.subject = '[' + S.siteName + '] ' + kind + ' - ' + (data['이름'] || '');
      data.from_name = S.siteName + ' 홈페이지';
      data['접수 사이트'] = S.domain;
      btn.disabled = true; btn.textContent = '전송 중...';
      var ac = window.AbortController ? new AbortController() : null;
      if (ac) setTimeout(function () { ac.abort(); }, 20000);
      fetch('https://api.web3forms.com/submit', {
        signal: ac ? ac.signal : undefined, method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(data)
      }).then(function (r) { return r.json(); }).then(function (res) {
        if (String(res.success) !== 'true') throw new Error(res.message || 'fail');
        f.reset(); msg.style.display = 'block';
        msg.textContent = '신청이 접수되었습니다. 담당자가 곧 연락드리겠습니다.';
      }).catch(function () {
        msg.style.display = 'block';
        msg.innerHTML = '전송에 실패했습니다. 전화(<a href="tel:' + S.phone + '">' + S.phone + '</a>)로 문의해 주세요.';
      }).finally(function () { btn.disabled = false; btn.textContent = '신청하기'; });
    });
  });
})();
