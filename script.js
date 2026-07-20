/* ══════════════════════════════════════════════
   EZRIEL JOURNALS — Navigation Logic
   ══════════════════════════════════════════════ */

(() => {
  'use strict';

  // ─── DOM References ───
  const header     = document.getElementById('navHeader');
  const hamburger  = document.getElementById('navHamburger');
  const mobileMenu = document.getElementById('mobileMenu');
  const body       = document.body;

  const desktopLinks = document.querySelectorAll('.nav__link[data-nav]');
  const mobileLinks  = document.querySelectorAll('.mobile-menu__link[data-nav]');
  const allNavLinks   = [...desktopLinks, ...mobileLinks];
  const sections      = document.querySelectorAll('main > section[id]');

  // ─── Scroll: Frosted‑glass header ───
  let ticking = false;

  const onScroll = () => {
    if (!ticking) {
      requestAnimationFrame(() => {
        header.classList.toggle('is-scrolled', window.scrollY > 10);
        ticking = false;
      });
      ticking = true;
    }
  };

  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll(); // init

  // ─── Mobile Menu Toggle (slide-down) ───
  const openMenu = () => {
    const inner = mobileMenu.querySelector('.mobile-menu__inner');
    // Measure the natural height of the content
    mobileMenu.style.maxHeight = inner.scrollHeight + 'px';
    mobileMenu.classList.add('is-open');
    mobileMenu.setAttribute('aria-hidden', 'false');
    hamburger.setAttribute('aria-expanded', 'true');
    body.classList.add('menu-open');
  };

  const closeMenu = () => {
    mobileMenu.style.maxHeight = '0';
    mobileMenu.classList.remove('is-open');
    mobileMenu.setAttribute('aria-hidden', 'true');
    hamburger.setAttribute('aria-expanded', 'false');
    body.classList.remove('menu-open');
  };

  hamburger.addEventListener('click', () => {
    const isOpen = hamburger.getAttribute('aria-expanded') === 'true';
    isOpen ? closeMenu() : openMenu();
  });

  // Close on Escape
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') closeMenu();
  });

  // Close when a mobile link is tapped
  mobileLinks.forEach((link) => {
    link.addEventListener('click', () => {
      closeMenu();
    });
  });

  // ─── Active Link: Intersection Observer ───
  const setActive = (navId) => {
    allNavLinks.forEach((link) => {
      link.classList.toggle('active', link.dataset.nav === navId);
    });
  };

  if (sections.length) {
    const observerOptions = {
      root: null,
      rootMargin: '-40% 0px -60% 0px',
      threshold: 0,
    };

    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          setActive(entry.target.id);
        }
      });
    }, observerOptions);

    sections.forEach((section) => observer.observe(section));
  }

  // ─── Smooth scroll offset for sticky nav ───
  allNavLinks.forEach((link) => {
    link.addEventListener('click', (e) => {
      const href = link.getAttribute('href');
      if (!href || !href.startsWith('#')) return;

      const target = document.querySelector(href);
      if (!target) return;

      e.preventDefault();

      const navHeight = header.offsetHeight;
      const top = target.getBoundingClientRect().top + window.scrollY - navHeight;

      window.scrollTo({ top, behavior: 'smooth' });

      // Update URL without scroll jump
      history.pushState(null, '', href);
    });
  });

  // ─── Resize: close mobile menu if viewport grows ───
  const mql = window.matchMedia('(min-width: 769px)');
  mql.addEventListener('change', (e) => {
    if (e.matches) closeMenu();
  });
  // ─── Product Gallery Image Switching ───
  const thumbnails = document.querySelectorAll('.product-gallery__thumb');
  const mainImage = document.querySelector('.product-gallery__main img');

  if (thumbnails.length && mainImage) {
    thumbnails.forEach(thumb => {
      thumb.addEventListener('click', () => {
        // Remove active class from all
        thumbnails.forEach(t => t.classList.remove('is-active'));
        // Add to clicked
        thumb.classList.add('is-active');
        // Update main image source
        const newSrc = thumb.querySelector('img').getAttribute('src');
        
        // Simple fade out/in effect
        mainImage.style.opacity = '0';
        setTimeout(() => {
          mainImage.setAttribute('src', newSrc);
          mainImage.style.opacity = '1';
        }, 150);
      });
    });
  }

  // ─── Fade-in on Scroll ───
  const fadeElements = document.querySelectorAll('.fade-in-section');
  if (fadeElements.length) {
    const fadeObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          fadeObserver.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -100px 0px', threshold: 0.1 });

    fadeElements.forEach(el => fadeObserver.observe(el));
  }

  // ─── Dynamic Pricing & WhatsApp URL ───
  const purchaseBlock = document.getElementById('purchaseBlock');
  if (purchaseBlock) {
    const pricePerItem = parseInt(purchaseBlock.getAttribute('data-price'), 10);
    const productName = purchaseBlock.getAttribute('data-product-name');
    const qtyInput = purchaseBlock.querySelector('.qty-input');
    const totalValueDisplay = purchaseBlock.querySelector('.product-total__value');
    const orderBtn = document.getElementById('orderBtn');

    const whatsappPhone = '2347075064812';

    const updatePriceAndLink = () => {
      let qty = parseInt(qtyInput.value, 10) || 1;
      if (qty < 1) {
        qty = 1;
        qtyInput.value = 1;
      }
      if (qty > 99) {
        qty = 99;
        qtyInput.value = 99;
      }
      
      const total = pricePerItem * qty;
      totalValueDisplay.textContent = '₦' + total.toLocaleString('en-US');

      const message = `Hello, I'm interested in ordering the ${productName}.\nQuantity: ${qty}\nPrice per item: ₦${pricePerItem.toLocaleString('en-US')}\nTotal Price: ₦${total.toLocaleString('en-US')}\n\nPlease let me know what customization information you need.`;
      
      orderBtn.href = `https://wa.me/${whatsappPhone}?text=${encodeURIComponent(message)}`;
    };

    qtyInput.addEventListener('input', updatePriceAndLink);
    qtyInput.addEventListener('change', updatePriceAndLink);
    
    const plusBtn = purchaseBlock.querySelector('.qty-plus');
    const minusBtn = purchaseBlock.querySelector('.qty-minus');
    
    if (plusBtn) {
      plusBtn.addEventListener('click', () => {
        qtyInput.stepUp();
        updatePriceAndLink();
      });
    }
    
    if (minusBtn) {
      minusBtn.addEventListener('click', () => {
        qtyInput.stepDown();
        updatePriceAndLink();
      });
    }

    updatePriceAndLink(); // Initialize on load
  }

  // ─── Copy Email ───
  const copyBtns = document.querySelectorAll('.footer-email-copy');
  copyBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const email = 'modeolaoluwa@gmail.com';
      navigator.clipboard.writeText(email).then(() => {
        const originalHtml = btn.innerHTML;
        btn.innerHTML = '<span class="copied-text">Copied!</span>';
        btn.classList.add('is-copied');
        setTimeout(() => {
          btn.innerHTML = originalHtml;
          btn.classList.remove('is-copied');
        }, 2000);
      });
    });
  });

  // ─── Dynamic Footer Year ───
  const yearEls = document.querySelectorAll('.currentYear');
  yearEls.forEach(el => {
    el.textContent = new Date().getFullYear();
  });

})();
