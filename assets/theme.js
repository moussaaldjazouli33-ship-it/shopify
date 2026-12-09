/* Éclat – thème Shopify santé & beauté */
(function () {
  'use strict';
  var T = window.theme || { routes: {}, strings: {} };
  var root = (window.Shopify && Shopify.routes && Shopify.routes.root) || '/';

  /* ---------- Utilitaires ---------- */
  function formatMoney(cents, format) {
    if (typeof cents === 'string') cents = cents.replace('.', '');
    format = format || T.moneyFormat || '{{amount}}';
    function fmt(n, precision, thousands, decimal) {
      thousands = thousands === undefined ? ',' : thousands;
      decimal = decimal === undefined ? '.' : decimal;
      if (isNaN(n) || n == null) return '0';
      n = (n / 100).toFixed(precision);
      var parts = n.split('.');
      var whole = parts[0].replace(/(\d)(?=(\d\d\d)+(?!\d))/g, '$1' + thousands);
      return whole + (parts[1] ? decimal + parts[1] : '');
    }
    var match = format.match(/\{\{\s*(\w+)\s*\}\}/);
    var value = '';
    switch (match ? match[1] : 'amount') {
      case 'amount_no_decimals': value = fmt(cents, 0); break;
      case 'amount_with_comma_separator': value = fmt(cents, 2, '.', ','); break;
      case 'amount_no_decimals_with_comma_separator': value = fmt(cents, 0, '.', ','); break;
      case 'amount_with_space_separator': value = fmt(cents, 2, ' ', ','); break;
      case 'amount_no_decimals_with_space_separator': value = fmt(cents, 0, ' ', ''); break;
      case 'amount_with_apostrophe_separator': value = fmt(cents, 2, "'", '.'); break;
      default: value = fmt(cents, 2);
    }
    return format.replace(/\{\{\s*\w+\s*\}\}/, value);
  }
  function $(sel, ctx) { return (ctx || document).querySelector(sel); }
  function $$(sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); }
  function postJSON(url, body) {
    return fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(body)
    }).then(function (r) {
      return r.json().then(function (data) {
        if (!r.ok) throw new Error(data.description || data.message || T.strings.error);
        return data;
      });
    });
  }

  /* ---------- Barre d'annonce ---------- */
  $$('[data-announcement]').forEach(function (bar) {
    var items = $$('.announcement__item', bar);
    if (items.length < 2) return;
    var i = 0;
    setInterval(function () {
      items[i].classList.remove('is-active');
      i = (i + 1) % items.length;
      items[i].classList.add('is-active');
    }, 4000);
  });

  /* ---------- Galerie ---------- */
  function showMedia(product, id) {
    var found = false;
    $$('.gallery__slide', product).forEach(function (s) {
      var on = String(s.dataset.mediaId) === String(id);
      if (on) found = true;
      s.classList.toggle('is-active', on);
    });
    if (!found) return;
    $$('.gallery__thumb', product).forEach(function (t) {
      t.classList.toggle('is-active', String(t.dataset.thumb) === String(id));
    });
  }
  document.addEventListener('click', function (e) {
    var thumb = e.target.closest('[data-thumb]');
    if (thumb) showMedia(thumb.closest('[data-product]'), thumb.dataset.thumb);
  });

  /* ---------- Quantité ---------- */
  document.addEventListener('click', function (e) {
    var btn = e.target.closest('[data-qty-minus],[data-qty-plus]');
    if (!btn) return;
    var input = $('input', btn.closest('[data-qty]'));
    var v = parseInt(input.value, 10) || 1;
    input.value = btn.hasAttribute('data-qty-plus') ? v + 1 : Math.max(1, v - 1);
  });

  /* ---------- Variantes ---------- */
  function priceHTML(v) {
    var html = '<div class="price' + (v.compare_at_price > v.price ? ' price--sale' : '') + '">';
    html += '<span class="price__current">' + formatMoney(v.price) + '</span>';
    if (v.compare_at_price > v.price) {
      html += '<s class="price__compare">' + formatMoney(v.compare_at_price) + '</s>';
      html += '<span class="price__badge">-' + Math.round((v.compare_at_price - v.price) * 100 / v.compare_at_price) + '%</span>';
    }
    return html + '</div>';
  }
  $$('[data-variant-picker]').forEach(function (picker) {
    var product = picker.closest('[data-product]');
    var variants = JSON.parse($('[data-variants]', picker).textContent);
    picker.addEventListener('change', function () {
      var selected = $$('fieldset', picker).map(function (fs) {
        var c = $('input:checked', fs);
        return c ? c.value : null;
      });
      $$('[data-option-value]', picker).forEach(function (el, i) { el.textContent = selected[i]; });
      var variant = variants.find(function (v) {
        return v.options.every(function (o, i) { return o === selected[i]; });
      });
      var btn = $('[data-add-button]', product);
      var codBtn = $('[data-cod-submit]', product);
      if (!variant) {
        if (btn) { btn.disabled = true; $('[data-add-label]', btn).textContent = T.strings.unavailable; }
        if (codBtn) codBtn.disabled = true;
        return;
      }
      var idInput = $('[data-variant-id]', product);
      if (idInput) idInput.value = variant.id;
      var price = $('[data-price]', product);
      if (price) price.innerHTML = priceHTML(variant);
      if (btn) {
        btn.disabled = !variant.available;
        $('[data-add-label]', btn).textContent = variant.available ? T.strings.addToCart : T.strings.soldOut;
      }
      if (codBtn) codBtn.disabled = !variant.available;
      if (variant.featured_media) showMedia(product, variant.featured_media.id);
      var cod = $('[data-cod]', product);
      if (cod) {
        cod.dataset.variantId = variant.id;
        cod.dataset.price = variant.price;
        updateCod(cod);
      }
      var sticky = $('[data-sticky-price]');
      if (sticky && product.hasAttribute('data-main')) sticky.textContent = formatMoney(variant.price);
      if (product.hasAttribute('data-main')) {
        history.replaceState({}, '', product.dataset.url + '?variant=' + variant.id);
      }
    });
  });

  /* ---------- Tiroir panier ---------- */
  var drawer = $('[data-cart-drawer]');
  function openDrawer() {
    if (!drawer) return;
    drawer.classList.add('is-open');
    drawer.setAttribute('aria-hidden', 'false');
    document.body.classList.add('no-scroll');
    var panel = $('.drawer__panel', drawer);
    if (panel) panel.focus();
  }
  function closeDrawer() {
    if (!drawer) return;
    drawer.classList.remove('is-open');
    drawer.setAttribute('aria-hidden', 'true');
    document.body.classList.remove('no-scroll');
  }
  function renderDrawer(html) {
    if (!drawer || !html) return;
    var doc = new DOMParser().parseFromString(html, 'text/html');
    var fresh = doc.querySelector('[data-cart-drawer]');
    if (!fresh) return;
    $('.drawer__panel', drawer).innerHTML = fresh.querySelector('.drawer__panel').innerHTML;
    updateCount(parseInt(fresh.dataset.count, 10) || 0);
  }
  function updateCount(n) {
    $$('[data-cart-count]').forEach(function (el) {
      el.textContent = n;
      el.hidden = n === 0;
    });
  }
  document.addEventListener('click', function (e) {
    if (e.target.closest('[data-drawer-close]')) { closeDrawer(); return; }
    var toggle = e.target.closest('[data-cart-toggle]');
    if (toggle && drawer) { e.preventDefault(); openDrawer(); return; }
    var line = e.target.closest('[data-line-change]');
    if (line) {
      line.disabled = true;
      postJSON(T.routes.cart_change_url + '.js', {
        line: parseInt(line.dataset.lineChange, 10),
        quantity: parseInt(line.dataset.quantity, 10),
        sections: 'cart-drawer'
      }).then(function (cart) {
        renderDrawer(cart.sections && cart.sections['cart-drawer']);
      }).catch(function () { location.reload(); });
    }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeDrawer(); });

  /* ---------- Ajout au panier AJAX ---------- */
  document.addEventListener('submit', function (e) {
    var form = e.target.closest('[data-product-form]');
    if (!form || T.cartType !== 'drawer' || !drawer) return;
    e.preventDefault();
    var btn = $('[data-add-button]', form);
    var err = $('[data-form-error]', form);
    btn.classList.add('is-loading');
    btn.disabled = true;
    err.hidden = true;
    var data = new FormData(form);
    $$('input[form="' + form.id + '"]').forEach(function (i) { data.set(i.name, i.value); });
    data.append('sections', 'cart-drawer');
    fetch(T.routes.cart_add_url + '.js', { method: 'POST', headers: { Accept: 'application/json' }, body: data })
      .then(function (r) { return r.json().then(function (d) { if (!r.ok) throw new Error(d.description || T.strings.error); return d; }); })
      .then(function (res) {
        renderDrawer(res.sections && res.sections['cart-drawer']);
        openDrawer();
      })
      .catch(function (error) { err.textContent = error.message; err.hidden = false; })
      .finally(function () { btn.classList.remove('is-loading'); btn.disabled = false; });
  });

  /* ---------- Formulaire paiement à la livraison (COD) ---------- */
  function codState(cod) {
    var form = $('[data-cod-form]', cod);
    var qtyInput = $('input[name="cod_qty"]:checked', form);
    var qty = qtyInput ? parseInt(qtyInput.value, 10) : 1;
    var discount = qtyInput ? parseFloat(qtyInput.dataset.discount) || 0 : 0;
    var price = parseInt(cod.dataset.price, 10);
    var subtotal = Math.round(price * qty * (100 - discount) / 100);
    var region = $('[data-cod-region]', form);
    var opt = region && region.selectedIndex > 0 ? region.options[region.selectedIndex] : null;
    var deliveryInput = $('input[name="delivery"]:checked', form);
    var delivery = deliveryInput ? deliveryInput.value : 'home';
    var fee = null;
    if (opt) {
      var custom = delivery === 'desk' ? opt.dataset.desk : opt.dataset.home;
      fee = custom !== '' && custom !== undefined && !isNaN(parseFloat(custom))
        ? Math.round(parseFloat(custom) * 100)
        : parseInt(delivery === 'desk' ? cod.dataset.feeDesk : cod.dataset.feeHome, 10);
    }
    return { qty: qty, discount: discount, subtotal: subtotal, fee: fee, delivery: delivery, region: opt ? opt.value : '' };
  }
  function updateCod(cod) {
    var s = codState(cod);
    var price = parseInt(cod.dataset.price, 10);
    [1, 2, 3].forEach(function (i) {
      var el = $('[data-offer-price="' + i + '"]', cod);
      if (!el) return;
      var input = el.closest('label').querySelector('input');
      var d = parseFloat(input.dataset.discount) || 0;
      el.textContent = formatMoney(Math.round(price * i * (100 - d) / 100));
      var cmp = $('[data-offer-compare="' + i + '"]', cod);
      if (cmp) cmp.textContent = formatMoney(price * i);
    });
    $('[data-cod-subtotal]', cod).textContent = formatMoney(s.subtotal);
    $('[data-cod-shipping]', cod).textContent = s.fee === null ? T.strings.codChoose : (s.fee === 0 ? T.strings.codFree : formatMoney(s.fee));
    $('[data-cod-total]', cod).textContent = formatMoney(s.subtotal + (s.fee || 0));
  }
  $$('[data-cod]').forEach(function (cod) {
    var form = $('[data-cod-form]', cod);
    form.addEventListener('change', function () { updateCod(cod); });
    updateCod(cod);

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var err = $('[data-cod-error]', form);
      var btn = $('[data-cod-submit]', form);
      err.hidden = true;
      $$('.is-invalid', form).forEach(function (el) { el.classList.remove('is-invalid'); });

      var invalid = $$('[required]', form).filter(function (el) { return !el.value.trim(); });
      var phone = form.elements.phone;
      var pattern = phone.getAttribute('pattern');
      var phoneValue = phone.value.replace(/[\s.-]/g, '');
      if (phoneValue && pattern && !new RegExp(pattern).test(phoneValue)) {
        phone.classList.add('is-invalid');
        err.textContent = T.strings.codInvalidPhone;
        err.hidden = false;
        phone.focus();
        return;
      }
      if (invalid.length) {
        invalid.forEach(function (el) { el.classList.add('is-invalid'); });
        err.textContent = T.strings.codRequired;
        err.hidden = false;
        invalid[0].focus();
        return;
      }

      var s = codState(cod);
      var name = form.elements.name.value.trim();
      var parts = name.split(/\s+/);
      var first = parts.shift();
      var last = parts.join(' ') || first;
      var city = form.elements.city.value.trim();
      var address = form.elements.address.value.trim();
      var deliveryLabel = s.delivery === 'desk' ? 'Point de retrait' : 'Domicile';

      btn.classList.add('is-loading');
      btn.disabled = true;

      // Lien panier officiel Shopify (cart permalink) : crée le panier ET pré-remplit
      // la page de paiement avec ce que le client vient de saisir -> il ne remplit qu'une fois.
      var phoneIntl = phoneValue.replace(/^00/, '+');
      if (phoneIntl.charAt(0) !== '+' && cod.dataset.country === 'TD') phoneIntl = '+235' + phoneIntl;
      var params = new URLSearchParams();
      // Champ « Contact » obligatoire chez Shopify : on y met une adresse technique tirée du numéro
      // (domaine example.com réservé : aucun e-mail n'est jamais livré). Le vrai numéro est dans l'adresse de livraison.
      params.set('checkout[email]', phoneIntl.replace(/\D/g, '') + '@example.com');
      params.set('checkout[shipping_address][first_name]', first);
      params.set('checkout[shipping_address][last_name]', last);
      params.set('checkout[shipping_address][address1]', address || (city + ' (' + deliveryLabel + ')'));
      params.set('checkout[shipping_address][city]', city + (s.region ? ', ' + s.region : ''));
      params.set('checkout[shipping_address][country]', cod.dataset.country);
      params.set('checkout[shipping_address][phone]', phoneIntl);
      params.set('attributes[Mode de paiement]', 'Paiement à la livraison');
      params.set('attributes[Téléphone]', phoneIntl);
      params.set('attributes[Province]', s.region);
      params.set('attributes[Ville / quartier]', city);
      params.set('attributes[Livraison]', deliveryLabel);
      params.set('note', 'Paiement à la livraison - ' + name + ' - ' + phoneIntl + ' - ' + s.region + ', ' + city + (address ? ' - ' + address : '') + ' (' + deliveryLabel + ')');
      window.location.href = root + 'cart/' + parseInt(cod.dataset.variantId, 10) + ':' + s.qty + '?' + params.toString();
    });
  });

  // Retour arrière depuis la page de paiement : réactiver le bouton « Commander »
  window.addEventListener('pageshow', function () {
    $$('[data-cod-submit].is-loading').forEach(function (b) { b.classList.remove('is-loading'); b.disabled = false; });
  });

  /* ---------- Barre « Commander » fixe (mobile) ---------- */
  var stickyBar = $('[data-sticky-cta]');
  if (stickyBar) {
    var target = $('[data-main] [data-cod]') || $('[data-main] .product__buy');
    if (target && 'IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        var e = entries[0];
        stickyBar.hidden = e.isIntersecting;
      }, { threshold: 0 }).observe(target);
      $('[data-sticky-cta-button]', stickyBar).addEventListener('click', function () {
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        var first = $('input[name="name"]', target);
        if (first) setTimeout(function () { first.focus({ preventScroll: true }); }, 600);
      });
    }
  }

  /* ---------- Avant / Après ---------- */
  $$('[data-compare]').forEach(function (el) {
    var range = $('[data-compare-range]', el);
    range.addEventListener('input', function () { el.style.setProperty('--pos', range.value + '%'); });
  });

  /* ---------- Menu mobile : fermer en cliquant un lien ---------- */
  $$('[data-mobile-nav] a').forEach(function (a) {
    a.addEventListener('click', function () { a.closest('details').removeAttribute('open'); });
  });
  /* ---------- Apparition au défilement ---------- */
  var reveals = $$('[data-reveal]');
  if ('IntersectionObserver' in window) {
    var groups = new Map();
    reveals.forEach(function (el) {
      var parent = el.parentElement;
      var i = groups.get(parent) || 0;
      el.style.setProperty('--delay', Math.min(i, 6) * 0.09 + 's');
      groups.set(parent, i + 1);
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('is-visible'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('is-visible'); });
  }

  /* ---------- En-tête : ombre au défilement ---------- */
  var header = $('[data-header]');
  if (header) {
    var onScroll = function () { header.classList.toggle('is-scrolled', window.scrollY > 10); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* ---------- Vidéos : son et lecture à l'écran ---------- */
  document.addEventListener('click', function (e) {
    var btn = e.target.closest('[data-reel-sound]');
    if (!btn) return;
    var video = btn.parentElement.querySelector('video');
    if (!video) return;
    $$('[data-reels] video').forEach(function (v) { if (v !== video) v.muted = true; });
    video.muted = !video.muted;
    if (!video.muted) video.play();
  });
  if ('IntersectionObserver' in window) {
    var vio = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        var v = e.target;
        if (e.isIntersecting) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else { v.pause(); }
      });
    }, { threshold: 0.25 });
    $$('video[autoplay]').forEach(function (v) { vio.observe(v); });
  }
})();
