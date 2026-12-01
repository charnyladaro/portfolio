/* ============================================================
   Charnyl Adaro — Pentester Portfolio
   Navigation, reveal animations, scroll state, footer year.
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

    /* ---------- Footer year ---------- */

    var year = doc.getElementById('year');
    if (year) year.textContent = new Date().getFullYear();
})();
