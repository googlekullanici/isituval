(function () {
  var C = window.SITE || {};

  // mobil menü
  var b = document.querySelector('.burger'), n = document.querySelector('nav.main');
  if (b) b.addEventListener('click', function () { n.classList.toggle('open'); });

  // çerez bildirimi
  var ck = document.querySelector('.cookie');
  try { if (ck && !localStorage.getItem('ck_ok')) ck.style.display = 'block'; } catch (e) { if (ck) ck.style.display = 'block'; }
  var ckb = document.querySelector('.cookie .btn');
  if (ckb) ckb.addEventListener('click', function () { try { localStorage.setItem('ck_ok', '1'); } catch (e) {} ck.style.display = 'none'; });

  function wa(text) { var u = 'https://wa.me/' + C.whatsapp + '?text=' + encodeURIComponent(text); var w = window.open(u, '_blank'); if (!w) location.href = u; }

  // tüketim hesaplayıcı
  var calc = document.getElementById('calc');
  if (calc) {
    var m = calc.querySelector('#c-model'), h = calc.querySelector('#c-hours'), p = calc.querySelector('#c-price'), t = calc.querySelector('#c-therm');
    var outM = document.getElementById('c-month'), outD = document.getElementById('c-day');
    function run() {
      var w = +m.value, hours = Math.min(24, Math.max(1, +h.value || 0)), price = +p.value || 0, duty = +t.value;
      var day = w / 1000 * hours * duty * price;
      outD.textContent = day.toFixed(2).replace('.', ',') + ' TL / gün';
      outM.textContent = Math.round(day * 30).toLocaleString('tr-TR') + ' TL';
    }
    [m, h, p, t].forEach(function (el) { el.addEventListener('input', run); });
    run();
  }

  // yorumlar
  var box = document.getElementById('reviews');
  if (box) {
    var list = window.YORUMLAR || [];
    var sum = document.getElementById('rating-sum');
    function stars(n) { return '★★★★★'.slice(0, n) + '☆☆☆☆☆'.slice(0, 5 - n); }
    if (!list.length) {
      box.innerHTML = '<div class="empty-reviews"><b>Henüz yorum yok.</b><br>Isı Tuval kullanıyorsanız deneyiminizi aşağıdan paylaşın, ilk yorum sizinki olsun.</div>';
      box.classList.remove('g3');
      if (sum) sum.style.display = 'none';
    } else {
      var avg = list.reduce(function (a, r) { return a + r.puan; }, 0) / list.length;
      if (sum) sum.innerHTML = '<b>' + avg.toFixed(1).replace('.', ',') + '</b><div><div class="stars">' + stars(Math.round(avg)) + '</div><small>' + list.length + ' müşteri değerlendirmesi</small></div>';
      box.innerHTML = list.map(function (r) {
        return '<div class="review"><div class="stars">' + stars(r.puan) + '</div><p>“' + r.metin + '”</p><div class="who">' + r.ad + ' <span>· ' + (r.sehir || '') + (r.model ? ' · ' + r.model : '') + '</span></div></div>';
      }).join('');
    }
  }

  // yorum formu (yıldız seçimi + WhatsApp'a gönderim)
  var rf = document.getElementById('review-form');
  if (rf) {
    var pick = rf.querySelector('.star-pick'), val = 5;
    function paint() { [].forEach.call(pick.children, function (s, i) { s.classList.toggle('on', i < val); }); }
    [].forEach.call(pick.children, function (s, i) { s.addEventListener('click', function () { val = i + 1; paint(); }); });
    paint();
    rf.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = rf.elements;
      wa('Isı Tuval yorumum\nAd: ' + f.ad.value + '\nŞehir: ' + f.sehir.value + '\nModel: ' + f.model.value + '\nPuan: ' + val + '/5\nYorum: ' + f.metin.value);
    });
  }

  // iletişim / bayilik formları → WhatsApp
  [].forEach.call(document.querySelectorAll('form[data-wa]'), function (fm) {
    fm.addEventListener('submit', function (e) {
      e.preventDefault();
      var lines = [fm.getAttribute('data-wa')];
      [].forEach.call(fm.elements, function (el) { if (el.name && el.value) lines.push(el.getAttribute('data-label') + ': ' + el.value); });
      wa(lines.join('\n'));
    });
  });

})();

// kırmızı bant arka planı: nokta ağı animasyonu
(function () {
  [].forEach.call(document.querySelectorAll('canvas.net'), function (cv) {
    var ctx = cv.getContext('2d'), pts = [], W, H, dpr = window.devicePixelRatio || 1;
    function size() {
      W = cv.offsetWidth; H = cv.offsetHeight; cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var n = Math.round(W * H / 14000); pts = [];
      for (var i = 0; i < n; i++) pts.push({ x: Math.random() * W, y: Math.random() * H, vx: (Math.random() - .5) * .4, vy: (Math.random() - .5) * .4 });
    }
    function draw() {
      ctx.clearRect(0, 0, W, H);
      for (var i = 0; i < pts.length; i++) {
        var p = pts[i]; p.x += p.vx; p.y += p.vy;
        if (p.x < 0 || p.x > W) p.vx *= -1; if (p.y < 0 || p.y > H) p.vy *= -1;
        ctx.fillStyle = 'rgba(255,255,255,.55)'; ctx.beginPath(); ctx.arc(p.x, p.y, 1.8, 0, 6.3); ctx.fill();
        for (var j = i + 1; j < pts.length; j++) {
          var q = pts[j], dx = p.x - q.x, dy = p.y - q.y, d = dx * dx + dy * dy;
          if (d < 16000) { ctx.strokeStyle = 'rgba(255,255,255,' + (0.18 * (1 - d / 16000)) + ')'; ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(q.x, q.y); ctx.stroke(); }
        }
      }
      requestAnimationFrame(draw);
    }
    size(); window.addEventListener('resize', size); draw();
  });
})();
