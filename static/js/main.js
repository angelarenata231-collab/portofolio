/**
 * ANGELA RENATA EVLYNE — PORTFOLIO JAVASCRIPT
 * Inspired by ekawahyu-portofolio.vercel.app
 * Floating navbar with mascot, scroll spy, tab filtering, modals, reveals & smooth interactions
 */

document.addEventListener("DOMContentLoaded", () => {
  // 1. Year in footer
  const yearEl = document.getElementById("year");
  if (yearEl) {
    yearEl.textContent = new Date().getFullYear();
  }

  // 2. Flash Message Toasts Auto-dismiss
  const toasts = document.querySelectorAll(".flash-toast");
  toasts.forEach((toast) => {
    setTimeout(() => {
      toast.style.opacity = "0";
      toast.style.transform = "translateY(-10px)";
      toast.style.transition = "all 0.3s ease";
      setTimeout(() => toast.remove(), 350);
    }, 4500);
  });

  // 3. Mobile Navigation Toggle
  const mobileToggle = document.querySelector(".mobile-toggle");
  const navMenu = document.querySelector(".nav-menu");
  if (mobileToggle && navMenu) {
    mobileToggle.addEventListener("click", () => {
      const isOpen = navMenu.classList.toggle("is-open");
      mobileToggle.setAttribute("aria-expanded", String(isOpen));
    });

    navMenu.querySelectorAll(".nav-btn").forEach((link) => {
      link.addEventListener("click", () => {
        navMenu.classList.remove("is-open");
        mobileToggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  // 4. Scroll Spy & Active Nav Item with Animated Mascot
  const navLinks = document.querySelectorAll('.nav-btn[href^="#"]');
  const sections = ["home", "about", "skills", "portfolio", "experience", "contact"]
    .map((id) => document.getElementById(id))
    .filter(Boolean);

  function setActiveNav(targetId) {
    navLinks.forEach((link) => {
      const href = link.getAttribute("href");
      const isActive = href === `#${targetId}`;
      link.classList.toggle("active", isActive);
    });
  }

  if ("IntersectionObserver" in window && sections.length) {
    const observerOptions = {
      root: null,
      rootMargin: "-25% 0px -45% 0px",
      threshold: 0,
    };

    const sectionObserver = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          setActiveNav(entry.target.id);
        }
      });
    }, observerOptions);

    sections.forEach((section) => sectionObserver.observe(section));
  }

  // 5. Back to Top Button
  const backToTopBtn = document.querySelector(".back-to-top");
  if (backToTopBtn) {
    window.addEventListener("scroll", () => {
      if (window.scrollY > 400) {
        backToTopBtn.classList.add("is-visible");
      } else {
        backToTopBtn.classList.remove("is-visible");
      }
    }, { passive: true });

    backToTopBtn.addEventListener("click", () => {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  // 6. Reveal on Scroll Animation
  const revealElements = document.querySelectorAll(".reveal-on-scroll");
  if ("IntersectionObserver" in window) {
    const revealObserver = new IntersectionObserver(
      (entries, obs) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-revealed");
            obs.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.1 }
    );

    revealElements.forEach((el) => revealObserver.observe(el));
  } else {
    revealElements.forEach((el) => el.classList.add("is-revealed"));
  }

  // 7. Portfolio Tabs Filtering
  const tabPills = document.querySelectorAll(".portfolio-tab-pill");
  const projectCards = document.querySelectorAll(".project-card");
  const certPanel = document.getElementById("panel-certificates");
  const awardPanel = document.getElementById("panel-awards");
  const projectsGrid = document.querySelector(".projects-grid");

  tabPills.forEach((pill) => {
    pill.addEventListener("click", () => {
      const filter = pill.getAttribute("data-filter");

      tabPills.forEach((p) => p.classList.remove("is-active"));
      pill.classList.add("is-active");

      if (filter === "certificates") {
        if (projectsGrid) projectsGrid.style.display = "none";
        if (awardPanel) awardPanel.style.display = "none";
        if (certPanel) certPanel.style.display = "grid";
      } else if (filter === "awards") {
        if (projectsGrid) projectsGrid.style.display = "none";
        if (certPanel) certPanel.style.display = "none";
        if (awardPanel) awardPanel.style.display = "block";
      } else {
        // Project category filtering
        if (certPanel) certPanel.style.display = "none";
        if (awardPanel) awardPanel.style.display = "none";
        if (projectsGrid) projectsGrid.style.display = "grid";

        projectCards.forEach((card) => {
          const cat = card.getAttribute("data-category") || "";
          if (filter === "all" || cat.toLowerCase().includes(filter.toLowerCase())) {
            card.style.display = "flex";
            setTimeout(() => {
              card.style.opacity = "1";
              card.style.transform = "translateY(0)";
            }, 50);
          } else {
            card.style.opacity = "0";
            card.style.transform = "translateY(10px)";
            setTimeout(() => {
              card.style.display = "none";
            }, 250);
          }
        });
      }
    });
  });

  // 8. Modal / Lightbox Handlers
  const modalBackdrop = document.getElementById("global-modal");
  const modalTitle = document.getElementById("modal-title");
  const modalBody = document.getElementById("modal-body");
  const modalCloseBtn = document.getElementById("modal-close-btn");

  function openModal(titleHtml, contentHtml) {
    if (!modalBackdrop) return;
    if (modalTitle) modalTitle.innerHTML = titleHtml;
    if (modalBody) modalBody.innerHTML = contentHtml;
    modalBackdrop.classList.add("is-open");
    document.body.style.overflow = "hidden";
  }

  function closeModal() {
    if (!modalBackdrop) return;
    modalBackdrop.classList.remove("is-open");
    document.body.style.overflow = "";
  }

  if (modalCloseBtn) {
    modalCloseBtn.addEventListener("click", closeModal);
  }

  if (modalBackdrop) {
    modalBackdrop.addEventListener("click", (e) => {
      if (e.target === modalBackdrop) closeModal();
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && modalBackdrop.classList.contains("is-open")) {
        closeModal();
      }
    });
  }

  // Certificate Card click to preview
  document.querySelectorAll(".btn-view-cert").forEach((btn) => {
    btn.addEventListener("click", (e) => {
      e.preventDefault();
      const card = btn.closest(".cert-card");
      if (!card) return;
      const title = card.querySelector(".cert-title")?.textContent || "Sertifikat";
      const issuer = card.querySelector(".cert-issuer-badge")?.textContent || "";
      const imgSrc = card.querySelector(".cert-preview-box img")?.getAttribute("src") || "";
      const date = card.querySelector(".cert-date")?.textContent || "";
      const pdfUrl = card.getAttribute("data-pdf") || "";

      let pdfBtnHtml = "";
      if (pdfUrl) {
        pdfBtnHtml = `
          <div style="margin-top: 1.25rem;">
            <a href="${pdfUrl}" target="_blank" rel="noopener noreferrer" class="btn-primary" style="display: inline-flex; font-size: 0.88rem; padding: 0.6rem 1.4rem;">
              Buka Berkas PDF Asli ↗
            </a>
          </div>
        `;
      }

      const content = `
        <div style="text-align: center;">
          <img src="${imgSrc}" alt="${title}" class="modal-cert-img" style="max-height: 480px; object-fit: contain; margin: 0 auto 1.25rem auto;" />
          <div style="display: inline-block; padding: 0.3rem 0.8rem; background: rgba(6,182,212,0.15); border: 1px solid rgba(6,182,212,0.3); border-radius: 9999px; color: #67e8f9; font-size: 0.8rem; font-weight: 700; margin-bottom: 0.5rem;">${issuer}</div>
          <p style="color: #94a3b8; font-size: 0.9rem;">${date}</p>
          ${pdfBtnHtml}
        </div>
      `;
      openModal(title, content);
    });
  });

  // Project Card Detail modal
  document.querySelectorAll(".btn-project-detail").forEach((btn) => {
    btn.addEventListener("click", (e) => {
      e.preventDefault();
      const card = btn.closest(".project-card");
      if (!card) return;
      const title = card.querySelector(".project-title")?.textContent || "Detail Proyek";
      const desc = card.querySelector(".project-desc")?.textContent || "";
      const tags = card.querySelector(".project-stack-wrap")?.innerHTML || "";
      const link = card.querySelector(".project-link-btn")?.getAttribute("href") || "";

      let linkBtnHtml = "";
      if (link && link !== "#") {
        linkBtnHtml = `
          <div style="margin-top: 1.5rem;">
            <a href="${link}" target="_blank" rel="noopener noreferrer" class="btn-primary" style="display: inline-flex; font-size: 0.9rem; padding: 0.65rem 1.4rem;">
              Buka Live Demo / Repository <span>↗</span>
            </a>
          </div>
        `;
      }

      const content = `
        <div style="color: #cbd5e1; font-size: 0.95rem; line-height: 1.7;">
          <p style="margin-bottom: 1.25rem;">${desc}</p>
          <h4 style="color: #ffffff; font-size: 0.85rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 0.65rem;">Teknologi yang Digunakan:</h4>
          <div style="display: flex; flex-wrap: wrap; gap: 0.4rem; margin-bottom: 1.25rem;">${tags}</div>
          ${linkBtnHtml}
        </div>
      `;
      openModal(title, content);
    });
  });

  // 9. Polaroid Gallery — Clean CSS Grid with IntersectionObserver entrance
  const polaroidArena = document.getElementById("polaroid-arena");
  const polaroidCards = document.querySelectorAll("#polaroid-arena .polaroid-card");

  if (polaroidArena && polaroidCards.length) {

    // Staggered entrance: reveal cards one-by-one as gallery enters viewport
    if ("IntersectionObserver" in window) {
      const cardObserver = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (entry.isIntersecting) {
              const cards = polaroidArena.querySelectorAll(".polaroid-card");
              cards.forEach((card, i) => {
                setTimeout(() => {
                  card.classList.add("is-visible");
                }, i * 90);
              });
              cardObserver.unobserve(entry.target);
            }
          });
        },
        { threshold: 0.12 }
      );
      cardObserver.observe(polaroidArena);
    } else {
      polaroidCards.forEach((c) => c.classList.add("is-visible"));
    }

    // Layout controls: the card data attributes remain the single source of position/rotation.
    const spreadBtn = document.getElementById("btn-toggle-spread");
    const gridBtn = document.getElementById("btn-toggle-grid");
    const stackBtn = document.getElementById("btn-toggle-stack");
    const statusText = document.getElementById("deck-status-text");
    const controlButtons = [spreadBtn, gridBtn, stackBtn].filter(Boolean);

    function setGalleryMode(mode) {
      const cards = Array.from(polaroidCards);
      controlButtons.forEach((button) => button.classList.remove("is-active"));
      const activeButton = mode === "spread" ? spreadBtn : mode === "grid" ? gridBtn : stackBtn;
      if (activeButton) activeButton.classList.add("is-active");
      polaroidArena.dataset.layoutMode = mode;

      if (mode === "grid") {
        polaroidArena.style.display = "grid";
        polaroidArena.style.gridTemplateColumns = "repeat(auto-fit, minmax(min(100%, 190px), 1fr))";
        polaroidArena.style.gap = "1.25rem";
        polaroidArena.style.minHeight = "0";
        cards.forEach((card) => {
          card.style.position = "relative";
          card.style.left = "auto";
          card.style.top = "auto";
          card.style.width = "100%";
          card.style.maxWidth = "240px";
          card.style.margin = "0 auto";
          card.style.zIndex = "1";
          card.style.transform = "rotate(0deg)";
        });
        if (statusText) statusText.textContent = `Tampilan grid · ${cards.length} dokumentasi`;
        return;
      }

      polaroidArena.style.display = "block";
      polaroidArena.style.position = "relative";
      polaroidArena.style.minHeight = mode === "stack" ? "430px" : "620px";
      cards.forEach((card, index) => {
        const x = Number(card.dataset.targetX || 0);
        const y = Number(card.dataset.targetY || 0);
        const rotation = Number(card.dataset.targetRot || 0);
        card.style.position = "absolute";
        card.style.left = "50%";
        card.style.top = "50%";
        card.style.width = "min( min(68vw, 245px), 100% )";
        card.style.margin = "0";
        card.style.zIndex = String(index + 1);
        if (mode === "stack") {
          const stackRotation = (index - (cards.length - 1) / 2) * 2.2;
          card.style.transform = `translate(-50%, -50%) rotate(${stackRotation}deg)`;
        } else {
          card.style.transform = `translate(calc(-50% + ${x * 285}px), calc(-50% + ${y * 205}px)) rotate(${rotation}deg)`;
        }
      });
      if (statusText) statusText.textContent = mode === "stack"
        ? `Tumpukan Polaroid · ${cards.length} dokumentasi`
        : `Sebaran Polaroid · ${cards.length} dokumentasi`;
    }

    if (spreadBtn) spreadBtn.addEventListener("click", () => setGalleryMode("spread"));
    if (gridBtn) gridBtn.addEventListener("click", () => setGalleryMode("grid"));
    if (stackBtn) stackBtn.addEventListener("click", () => setGalleryMode("stack"));

    // Click Polaroid to Open Modal (full-size photo + caption)
    polaroidCards.forEach((card) => {
      card.addEventListener("click", () => {
        const title = card.querySelector(".polaroid-title")?.textContent || "Dokumentasi Kampus";
        const sub = card.querySelector(".polaroid-sub")?.textContent || "";
        const imgSrc = card.querySelector(".polaroid-img-frame img")?.getAttribute("src") || "";

        const content = `
          <div style="text-align: center;">
            <img src="${imgSrc}" alt="${title}" class="modal-cert-img"
              style="max-height: 520px; width: 100%; object-fit: contain; border-radius: 8px; margin: 0 auto 1.25rem auto; display: block;" />
            <div style="display: inline-block; padding: 0.35rem 0.95rem; background: rgba(44,103,237,0.18); border: 1px solid rgba(60,132,246,0.35); border-radius: 9999px; color: #93c5fd; font-size: 0.85rem; font-weight: 700; margin-bottom: 0.5rem;">${title}</div>
            <p style="color: #cbd5e1; font-size: 0.9rem; margin-top: 0.3rem;">${sub}</p>
          </div>
        `;
        openModal(title, content);
      });
    });
  }
});
