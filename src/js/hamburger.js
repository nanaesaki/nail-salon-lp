const OPEN_LABEL = 'メニューを開く';
const CLOSE_LABEL = 'メニューを閉じる';

export function initHamburger() {
  const hamburger = document.getElementById('hamburger');
  const nav = document.getElementById('nav');
  const overlay = document.getElementById('navOverlay');

  if (!hamburger || !nav || !overlay) return;

  const open = () => {
    nav.classList.add('is-open');
    hamburger.classList.add('is-active');
    overlay.hidden = false;
    document.body.classList.add('is-locked');
    hamburger.setAttribute('aria-expanded', 'true');
    hamburger.setAttribute('aria-label', CLOSE_LABEL);
  };

  const close = () => {
    nav.classList.remove('is-open');
    hamburger.classList.remove('is-active');
    overlay.hidden = true;
    document.body.classList.remove('is-locked');
    hamburger.setAttribute('aria-expanded', 'false');
    hamburger.setAttribute('aria-label', OPEN_LABEL);
  };

  hamburger.addEventListener('click', () => {
    if (nav.classList.contains('is-open')) {
      close();
    } else {
      open();
    }
  });

  overlay.addEventListener('click', close);

  nav.addEventListener('click', (event) => {
    if (event.target.closest('.nav__link')) {
      close();
    }
  });

  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && nav.classList.contains('is-open')) {
      close();
      hamburger.focus();
    }
  });

  // デスクトップ幅にリサイズされた際は開閉状態をリセット
  window.addEventListener('resize', () => {
    if (window.innerWidth >= 1024 && nav.classList.contains('is-open')) {
      close();
    }
  });
}
