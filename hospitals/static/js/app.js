/* Small vanilla-JS helpers for the UI. No jQuery, no build step. */
(function () {
  'use strict';

  /* ---- Mobile menu on the public site ---- */
  var navToggle = document.querySelector('[data-nav-toggle]');
  var nav = document.querySelector('[data-nav]');
  if (navToggle && nav) {
    navToggle.addEventListener('click', function () {
      var open = nav.classList.toggle('is-open');
      navToggle.setAttribute('aria-expanded', String(open));
    });
  }

  /* ---- Slide-in sidebar on the admin area (small screens) ---- */
  var sidebar = document.querySelector('[data-sidebar]');
  var sidebarToggle = document.querySelector('[data-sidebar-toggle]');
  var backdrop = document.querySelector('[data-backdrop]');

  function closeSidebar() {
    if (!sidebar) return;
    sidebar.classList.remove('is-open');
    if (backdrop) backdrop.classList.remove('is-open');
    if (sidebarToggle) sidebarToggle.setAttribute('aria-expanded', 'false');
  }

  if (sidebar && sidebarToggle) {
    sidebarToggle.addEventListener('click', function () {
      var open = sidebar.classList.toggle('is-open');
      if (backdrop) backdrop.classList.toggle('is-open', open);
      sidebarToggle.setAttribute('aria-expanded', String(open));
    });
  }
  if (backdrop) backdrop.addEventListener('click', closeSidebar);
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeSidebar();
  });

  /* ---- Toast notifications: dismiss by click, and fade out on their own ---- */
  function dismiss(toast) {
    toast.classList.add('is-leaving');
    setTimeout(function () { toast.remove(); }, 260);
  }

  document.querySelectorAll('[data-toast]').forEach(function (toast, i) {
    var closeBtn = toast.querySelector('[data-toast-close]');
    if (closeBtn) closeBtn.addEventListener('click', function () { dismiss(toast); });
    setTimeout(function () { dismiss(toast); }, 6000 + i * 400);
  });

  /* ---- Ask before anything destructive ----
     Any <form data-confirm="message"> asks the question before it submits. */
  document.querySelectorAll('form[data-confirm]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      if (!window.confirm(form.getAttribute('data-confirm'))) e.preventDefault();
    });
  });

  /* ---- Search boxes submit themselves when cleared ---- */
  document.querySelectorAll('form[data-autosubmit] select').forEach(function (select) {
    select.addEventListener('change', function () { select.form.submit(); });
  });
})();
