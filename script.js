/* ============================================================
   Charnyl Adaro — Pentester Portfolio
   Navigation, reveal animations, writeup filters, copy buttons.
   ============================================================ */

(function () {
    'use strict';

    var doc = document;
    var navLinks = doc.getElementById('navLinks');
    var hamburger = doc.getElementById('hamburger');

    /* ---------- Mobile navigation ---------- */

    function closeMenu() {
        if (!navLinks || !hamburger) return;
        navLinks.classList.remove('active');
        hamburger.classList.remove('active');
        hamburger.setAttribute('aria-expanded', 'false');
        doc.body.style.overflow = '';
    }

    function toggleMenu() {
        if (!navLinks || !hamburger) return;
        var open = navLinks.classList.toggle('active');
        hamburger.classList.toggle('active', open);
        hamburger.setAttribute('aria-expanded', String(open));
        doc.body.style.overflow = open ? 'hidden' : '';
    }

    if (hamburger) {
        hamburger.addEventListener('click', function (event) {
            event.stopPropagation();
            toggleMenu();
        });
    }

    if (navLinks) {
        navLinks.addEventListener('click', function (event) {
            event.stopPropagation();
            if (event.target.closest('a')) closeMenu();
        });
    }

    doc.addEventListener('click', function (event) {
        if (!navLinks || !hamburger) return;
        if (navLinks.classList.contains('active') && !event.target.closest('.navbar')) {
            closeMenu();
        }
    });

    doc.addEventListener('keydown', function (event) {
        if (event.key === 'Escape') closeMenu();
    });

    /* ---------- Navbar scroll state + active section ---------- */

    var navbar = doc.querySelector('.navbar');
    var sections = doc.querySelectorAll('main section[id]');
    var links = doc.querySelectorAll('.nav-link');

    function onScroll() {
        if (navbar) navbar.classList.toggle('scrolled', window.scrollY > 24);

        if (!sections.length) return;

        var current = '';
        sections.forEach(function (section) {
            if (window.scrollY >= section.offsetTop - 180) {
                current = section.id;
            }
        });

        links.forEach(function (link) {
            var href = link.getAttribute('href') || '';
            if (href.charAt(0) !== '#') return;
            link.classList.toggle('active', href.slice(1) === current);
        });
    }

    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();

    /* ---------- Reveal on scroll ---------- */

    var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var revealItems = doc.querySelectorAll('[data-reveal]');

    if ('IntersectionObserver' in window && !reduced) {
        var revealObserver = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    entry.target.classList.add('is-visible');
                    revealObserver.unobserve(entry.target);
                }
            });
        }, { threshold: 0.08, rootMargin: '0px 0px -40px 0px' });

        revealItems.forEach(function (item) {
            item.classList.add('reveal');
            revealObserver.observe(item);
        });
    }

    /* ---------- Writeup filters ---------- */

    var filterButtons = doc.querySelectorAll('.filter-btn');
    var writeupCards = doc.querySelectorAll('#writeupGrid .writeup-card');
    var emptyState = doc.getElementById('emptyState');

    if (filterButtons.length && writeupCards.length) {
        filterButtons.forEach(function (button) {
            button.addEventListener('click', function () {
                var filter = button.getAttribute('data-filter');

                filterButtons.forEach(function (other) {
                    other.classList.toggle('active', other === button);
                });

                var visible = 0;
                writeupCards.forEach(function (card) {
                    var difficulty = card.getAttribute('data-difficulty') || '';
                    var os = card.getAttribute('data-os') || '';
                    var show = filter === 'all' || difficulty === filter || os === filter;
                    card.hidden = !show;
                    if (show) visible++;
                });

                if (emptyState) emptyState.hidden = visible !== 0;
            });
        });
    }

    /* ---------- Copy code buttons ---------- */

    var pres = doc.querySelectorAll('.prose pre');

    pres.forEach(function (pre) {
        var wrap = doc.createElement('div');
        wrap.className = 'code-wrap';
        pre.parentNode.insertBefore(wrap, pre);
        wrap.appendChild(pre);

        var button = doc.createElement('button');
        button.type = 'button';
        button.className = 'copy-btn';
        button.textContent = 'copy';
        button.setAttribute('aria-label', 'Copy code block');
        wrap.appendChild(button);

        button.addEventListener('click', function () {
            var code = pre.querySelector('code');
            var text = code ? code.innerText : pre.innerText;

            function done() {
                button.textContent = 'copied';
                button.classList.add('copied');
                window.setTimeout(function () {
                    button.textContent = 'copy';
                    button.classList.remove('copied');
                }, 1600);
            }

            if (navigator.clipboard && window.isSecureContext) {
                navigator.clipboard.writeText(text).then(done).catch(fallback);
            } else {
                fallback();
            }

            function fallback() {
                var area = doc.createElement('textarea');
                area.value = text;
                area.style.position = 'fixed';
                area.style.opacity = '0';
                doc.body.appendChild(area);
                area.select();
                try { doc.execCommand('copy'); done(); } catch (error) { /* no-op */ }
                doc.body.removeChild(area);
            }
        });
    });

    /* ---------- TOC active state ---------- */

    var tocLinks = doc.querySelectorAll('.toc-box a');
    var prose = doc.querySelector('.prose');
    var tocBox = doc.querySelector('.toc-box');

    // On narrow screens the TOC sits above the article; keep it collapsed.
    if (tocBox) {
        var narrow = window.matchMedia('(max-width: 1080px)');
        var syncToc = function () {
            if (narrow.matches) tocBox.removeAttribute('open');
            else tocBox.setAttribute('open', '');
        };
        syncToc();
        if (narrow.addEventListener) narrow.addEventListener('change', syncToc);
    }

    if (tocLinks.length && prose && 'IntersectionObserver' in window) {
        var headingMap = {};
        tocLinks.forEach(function (link) {
            var id = (link.getAttribute('href') || '').replace('#', '');
            var heading = doc.getElementById(id);
            if (heading) headingMap[id] = link;
        });

        var tocObserver = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (!entry.isIntersecting) return;
                tocLinks.forEach(function (link) { link.classList.remove('active'); });
                var active = headingMap[entry.target.id];
                if (active) active.classList.add('active');
            });
        }, { rootMargin: '-90px 0px -70% 0px', threshold: 0 });

        Object.keys(headingMap).forEach(function (id) {
            tocObserver.observe(doc.getElementById(id));
        });
    }

    /* ---------- Footer year ---------- */

    var year = doc.getElementById('year');
    if (year) year.textContent = new Date().getFullYear();
})();
