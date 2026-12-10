(() => {
  document.documentElement.classList.add('js');
  if (document.fonts && typeof document.fonts.load === 'function') {
    document.fonts.load('500 16px Fraunces').catch(() => {});
    document.fonts.load('400 16px Inter').catch(() => {});
    document.fonts.load('700 16px Inter').catch(() => {});
  }

  const toggle = document.querySelector('.nav-toggle');
  const navigation = document.querySelector('#site-navigation');
  if (toggle && navigation) {
    const close = (restoreFocus = false) => {
      navigation.dataset.open = 'false';
      toggle.setAttribute('aria-expanded', 'false');
      toggle.setAttribute('aria-label', 'Open menu');
      if (restoreFocus) toggle.focus();
    };
    toggle.addEventListener('click', () => {
      const opening = toggle.getAttribute('aria-expanded') !== 'true';
      navigation.dataset.open = String(opening);
      toggle.setAttribute('aria-expanded', String(opening));
      toggle.setAttribute('aria-label', opening ? 'Close menu' : 'Open menu');
    });
    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') close(true);
    });
    navigation.addEventListener('click', (event) => {
      if (event.target.closest('a')) close(false);
    });
  }

  const mobileActions = document.querySelector('.mobile-actions');
  if (mobileActions) {
    const suppressionReasons = new Set();
    const renderMobileActions = () => {
      const suppressed = suppressionReasons.size > 0;
      mobileActions.dataset.suppressed = String(suppressed);
      mobileActions.setAttribute('aria-hidden', String(suppressed));
    };
    const setSuppressed = (reason, suppressed) => {
      if (suppressed) suppressionReasons.add(reason);
      else suppressionReasons.delete(reason);
      renderMobileActions();
    };
    const heroActions = document.querySelector('.hero .actions, .home-hero-actions');
    if (heroActions && 'IntersectionObserver' in window) {
      setSuppressed('hero-actions-visible', true);
      const observer = new IntersectionObserver(([entry]) => {
        setSuppressed('hero-actions-visible', entry.isIntersecting);
      });
      observer.observe(heroActions);
    }
    const intakeForms = [...document.querySelectorAll('form[data-intake-form]')];
    const checkFormsInView = () => {
      if (!intakeForms.length) return;
      const viewH = window.innerHeight || 0;
      const anyVisible = intakeForms.some((form) => {
        const r = form.getBoundingClientRect();
        return r.top < viewH && r.bottom > 0;
      });
      setSuppressed('intake-form-visible', anyVisible);
    };
    if (intakeForms.length && 'IntersectionObserver' in window) {
      const visibleForms = new Set();
      const formObserver = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) visibleForms.add(entry.target);
          else visibleForms.delete(entry.target);
        });
        setSuppressed('intake-form-visible', visibleForms.size > 0);
      }, {threshold: 0});
      intakeForms.forEach((form) => formObserver.observe(form));
    }
    window.addEventListener('scroll', checkFormsInView, {passive: true});
    const isFormControl = (element) => element?.matches('form input, form select, form textarea, form button');
    document.addEventListener('focusin', (event) => {
      if (isFormControl(event.target)) setSuppressed('form-control-focused', true);
    });
    document.addEventListener('focusout', () => {
      window.setTimeout(() => setSuppressed('form-control-focused', isFormControl(document.activeElement)), 0);
    });
    renderMobileActions();
  }

  /* Interactive Forensic Track Pills (works with or without motion) */
  const forensicPills = [...document.querySelectorAll('[data-forensic-pill]')];
  const forensicDetail = document.querySelector('#forensic-detail-copy');
  if (forensicPills.length && forensicDetail) {
    forensicPills.forEach((pill) => {
      pill.addEventListener('click', () => {
        forensicPills.forEach((item) => item.setAttribute('aria-pressed', String(item === pill)));
        if (pill.dataset.detail) forensicDetail.textContent = pill.dataset.detail;
      });
    });
  }

  const feed = document.querySelector('#updates-feed');
  if (feed) {
    const FRESHNESS_WINDOW_MS = 14 * 24 * 60 * 60 * 1000;
    const status = document.querySelector('#updates-status');
    const refresh = document.querySelector('#refresh-updates');
    const render = async () => {
      refresh?.setAttribute('aria-busy', 'true');
      try {
        const feedUrl = feed.dataset.feedSrc || '/data/garden-grove-chemical-leak-updates.json';
        const response = await fetch(feedUrl, {cache: 'no-store'});
        if (!response.ok) throw new Error('Update feed unavailable');
        const data = await response.json();
        if (!data || !Array.isArray(data.updates) || !data.updates.length || typeof data.lastVerifiedUtc !== 'string') {
          throw new Error('Malformed update feed');
        }
        const verified = new Date(data.lastVerifiedUtc);
        if (Number.isNaN(verified.getTime()) || data.updates.some((item) => !item || !item.timeUtc || Number.isNaN(Date.parse(item.timeUtc)) || !item.title || !item.summary || !item.sourceLabel || !item.sourceUrl)) {
          throw new Error('Malformed update feed');
        }
        feed.replaceChildren(...data.updates.map((item) => {
          const li = document.createElement('li');
          const time = document.createElement('time');
          const heading = document.createElement('h3');
          const summary = document.createElement('p');
          const link = document.createElement('a');
          time.dateTime = item.timeUtc;
          time.textContent = new Date(item.timeUtc).toLocaleDateString('en-US', {year: 'numeric', month: 'long', day: 'numeric', timeZone: 'UTC'});
          heading.textContent = item.title;
          summary.textContent = item.summary;
          link.href = item.sourceUrl;
          link.textContent = `Source: ${item.sourceLabel}`;
          link.target = '_blank';
          link.rel = 'noopener noreferrer';
          li.append(time, heading, summary, link);
          return li;
        }));
        const verifiedLabel = verified.toLocaleDateString('en-US', {year: 'numeric', month: 'long', day: 'numeric', timeZone: 'UTC'});
        const stale = Date.now() - verified.getTime() > FRESHNESS_WINDOW_MS;
        status.classList.toggle('feed-status--stale', stale);
        status.dataset.feedState = stale ? 'stale' : 'fresh';
        status.setAttribute('role', stale ? 'alert' : 'status');
        status.textContent = stale
          ? `Update feed is stale. Last verified ${verifiedLabel}. Follow the official City and County sources below for current instructions.`
          : `Update feed last verified ${verifiedLabel}. Official emergency sources remain primary.`;
      } catch (error) {
        const malformed = error.message === 'Malformed update feed';
        status.classList.add('feed-status--stale');
        status.dataset.feedState = malformed ? 'malformed' : 'unavailable';
        status.setAttribute('role', 'alert');
        status.textContent = malformed
          ? 'The stored update feed is malformed and cannot be verified. Use the cited official City and County sources below for current instructions.'
          : 'The local update feed is unavailable. Use the cited official City and County sources below for current instructions.';
      } finally {
        refresh?.removeAttribute('aria-busy');
      }
    };
    refresh?.addEventListener('click', render);
    render();
  }
})();

/*
 * Scroll-Story Video & Motion-Graphics Engine.
 * Content is 100% legible without JavaScript or under prefers-reduced-motion: reduce.
 * Only html.motion activates sticky scroll-scrub runways and entrance reveals, and
 * native browser scrolling is never intercepted.
 */
(() => {
  const root = document.documentElement;
  const OBSERVER_FALLBACK_MS = 1600;

  const revealEverything = () => {
    document.querySelectorAll('[data-reveal]').forEach((element) => {
      element.dataset.revealed = 'true';
    });
    document.querySelectorAll('[data-timeline-step]').forEach((step) => {
      step.dataset.active = 'true';
    });
    document.querySelectorAll('[data-timeline]').forEach((section) => {
      section.style.setProperty('--timeline-progress', '1');
      section.style.setProperty('--bp-offset', '0');
    });
    document.querySelectorAll('.sweep-word').forEach((word) => {
      word.dataset.lit = 'true';
    });
    document.querySelectorAll('[data-ambient-video]').forEach((video) => {
      video.pause();
    });
  };

  const failOpen = () => {
    root.classList.remove('motion');
    revealEverything();
  };

  try {
    const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
    const capable = 'IntersectionObserver' in window && typeof window.requestAnimationFrame === 'function';
    if (!capable) return;

    const reveals = [...document.querySelectorAll('[data-reveal]')];
    const heroes = [...document.querySelectorAll('[data-hero]')];
    const timelines = [...document.querySelectorAll('[data-timeline]')];
    const sweepSections = [...document.querySelectorAll('[data-word-sweep]')];
    const practiceMatrix = document.querySelector('[data-practice-matrix]');
    const pointerStage = document.querySelector('[data-pointer-stage]');
    const ambientVideos = [...document.querySelectorAll('[data-ambient-video]')];

    const scrubStages = [...document.querySelectorAll('[data-scrub-stage]')].map((stage) => {
      const video = stage.querySelector('video[data-scrub-src]');
      return {
        stage,
        kind: stage.dataset.scrubStage,
        video,
        src: video?.dataset.scrubSrc || '',
        loaded: false,
        fetching: false,
        target: 0,
        current: 0,
        beats: [...stage.querySelectorAll('.hud-beat')],
        timeReadout: stage.querySelector('[data-scrub-time]'),
        dayReadout: stage.querySelector('[data-forensic-day]'),
        lockReadout: stage.querySelector('[data-forensic-locked]'),
        pills: [...stage.querySelectorAll('[data-forensic-pill]')],
      };
    });

    let hoveredPracticeIndex = -1;
    const practiceCards = practiceMatrix ? [...practiceMatrix.querySelectorAll('[data-practice-card]')] : [];
    const practicePlates = practiceMatrix ? [...practiceMatrix.querySelectorAll('[data-plate-id]')] : [];
    const hudTitle = document.querySelector('#practice-hud-title');
    const hudAdversary = document.querySelector('#practice-hud-adversary');
    const hudProof = document.querySelector('#practice-hud-proof');
    const hudLink = document.querySelector('#practice-hud-link');

    const activatePractice = (index) => {
      const card = practiceCards[index];
      if (!card) return;
      practiceCards.forEach((item, idx) => {
        item.dataset.active = String(idx === index);
      });
      const plateId = card.dataset.plate || 'hero-chamber';
      practicePlates.forEach((plate) => {
        plate.dataset.active = String(plate.dataset.plateId === plateId);
      });
      if (hudTitle && card.dataset.title) hudTitle.textContent = card.dataset.title;
      if (hudAdversary && card.dataset.adversary) hudAdversary.textContent = card.dataset.adversary;
      if (hudProof && card.dataset.proof) hudProof.textContent = card.dataset.proof;
      if (hudLink && card.dataset.href) hudLink.setAttribute('href', card.dataset.href);
    };

    practiceCards.forEach((card, index) => {
      card.addEventListener('pointerenter', () => {
        hoveredPracticeIndex = index;
        activatePractice(index);
      });
      card.addEventListener('mouseleave', () => {
        hoveredPracticeIndex = -1;
      });
      card.addEventListener('focusin', () => {
        activatePractice(index);
      });
    });

    let ptrTargetX = 0;
    let ptrTargetY = 0;
    let ptrX = 0;
    let ptrY = 0;
    const onPointerMove = (event) => {
      if (!pointerStage || window.innerWidth <= 900) return;
      const nx = (event.clientX / Math.max(1, window.innerWidth)) - 0.5;
      const ny = (event.clientY / Math.max(1, window.innerHeight)) - 0.5;
      ptrTargetX = nx * -12;
      ptrTargetY = ny * -10;
      onScroll();
    };

    const preloadScrubVideos = () => {
      scrubStages.forEach((item) => {
        if (!item.video || item.fetching) return;
        item.fetching = true;
        const markReady = () => {
          item.loaded = true;
          try {
            item.video.pause();
            item.video.currentTime = 0.01;
          } catch (_) {}
          onScroll();
        };
        if (item.video.readyState >= 1) {
          markReady();
          return;
        }
        item.video.addEventListener('loadedmetadata', markReady, {once: true});
        item.video.preload = 'auto';
        if (!item.video.currentSrc && !item.video.querySelector('source') && item.src) {
          item.video.src = item.src;
        }
        try {
          item.video.load();
        } catch (_) {}
      });
    };

    let running = false;
    let ticking = false;
    let observer = null;

    const clamp = (value) => Math.min(1, Math.max(0, value));

    const update = () => {
      ticking = false;
      if (!running) return;
      let needsAnotherFrame = false;

      const viewH = Math.max(1, window.innerHeight);
      const scrollable = root.scrollHeight - viewH;
      const offset = window.scrollY || window.pageYOffset || 0;
      root.style.setProperty('--scroll-progress', (scrollable > 0 ? clamp(offset / scrollable) : 0).toFixed(4));

      /* Pointer lerp */
      if (pointerStage) {
        ptrX += (ptrTargetX - ptrX) * 0.16;
        ptrY += (ptrTargetY - ptrY) * 0.16;
        pointerStage.style.setProperty('--ptr-x', `${ptrX.toFixed(2)}px`);
        pointerStage.style.setProperty('--ptr-y', `${ptrY.toFixed(2)}px`);
        if (Math.abs(ptrTargetX - ptrX) > 0.08 || Math.abs(ptrTargetY - ptrY) > 0.08) {
          needsAnotherFrame = true;
        }
      }

      /* Inner hero subtle parallax */
      heroes.forEach((hero) => {
        if (hero.hasAttribute('data-scrub-stage')) return;
        const rect = hero.getBoundingClientRect();
        const shift = rect.bottom > 0 ? Math.min(44, Math.max(0, -rect.top) * 0.1) : 44;
        hero.style.setProperty('--hero-parallax', `${shift.toFixed(2)}px`);
      });

      /* Pinned (Desktop) & Natural-Flow (Mobile) Scroll-Scrubbed Video Stages */
      scrubStages.forEach((item) => {
        const rect = item.stage.getBoundingClientRect();
        if (window.innerWidth <= 1024) {
          if (item.kind === 'hero') {
            item.target = clamp((72 - rect.top) / Math.max(1, rect.height * 0.78));
          } else {
            item.target = clamp((viewH * 0.86 - rect.top) / Math.max(1, rect.height * 0.85));
          }
        } else {
          const runway = Math.max(1, rect.height - viewH * 0.88);
          item.target = clamp(-rect.top / runway);
        }
        item.current += (item.target - item.current) * 0.3;
        if (Math.abs(item.target - item.current) > 0.0015) {
          needsAnotherFrame = true;
        } else {
          item.current = item.target;
        }

        const p = item.current;
        item.stage.style.setProperty('--stage-progress', Math.max(0.06, p).toFixed(4));

        if (item.video && item.loaded && Number.isFinite(item.video.duration) && item.video.duration > 0.1) {
          const desiredTime = clamp(p) * Math.max(0.05, item.video.duration - 0.05);
          if (Math.abs(item.video.currentTime - desiredTime) > 0.02) {
            try {
              item.video.currentTime = desiredTime;
            } catch (_) {}
          }
        }

        if (item.kind === 'hero') {
          const activeIdx = p < 0.34 ? 0 : (p < 0.68 ? 1 : 2);
          item.beats.forEach((beat, bIdx) => {
            beat.dataset.active = String(bIdx === activeIdx);
          });
          if (item.timeReadout) {
            const sec = Math.min(8, Math.floor(p * 8.4));
            item.timeReadout.textContent = `FRAME 00:0${sec} / 00:08`;
          }
        } else if (item.kind === 'forensic') {
          const thresholds = [0.2, 0.42, 0.64, 0.84];
          let lockedCount = 0;
          item.pills.forEach((pill, pIdx) => {
            const locked = p >= thresholds[pIdx];
            if (locked) lockedCount += 1;
            pill.dataset.locked = String(locked);
            const stateEl = pill.querySelector('.forensic-pill-state');
            if (stateEl) stateEl.textContent = locked ? `EXHIBIT 0${pIdx + 1} LOCKED` : 'VOLATILE RISK';
          });
          if (item.dayReadout) {
            const day = Math.min(90, Math.max(1, Math.round(1 + p * 89)));
            item.dayReadout.textContent = `DAY ${String(day).padStart(2, '0')} WINDOW`;
          }
          if (item.lockReadout) {
            item.lockReadout.textContent = `${lockedCount}/4 EXHIBITS LOCKED`;
          }
        }
      });

      /* Word-Block Manifesto Sweep */
      sweepSections.forEach((section) => {
        const words = [...section.querySelectorAll('.sweep-word')];
        if (!words.length) return;
        const rect = section.getBoundingClientRect();
        const sweepP = clamp((viewH * 0.84 - rect.top) / Math.max(1, viewH * 0.52 + rect.height * 0.4));
        const litCount = Math.round(sweepP * words.length);
        words.forEach((word, wIdx) => {
          word.dataset.lit = String(wIdx < litCount);
        });
      });

      /* Sticky Practice Matrix Active Card Detection */
      if (practiceCards.length && hoveredPracticeIndex < 0) {
        const focusLine = viewH * 0.46;
        let bestIdx = 0;
        let bestDist = Infinity;
        practiceCards.forEach((card, idx) => {
          const rect = card.getBoundingClientRect();
          const mid = (rect.top + rect.bottom) * 0.5;
          const dist = Math.abs(mid - focusLine);
          if (dist < bestDist) {
            bestDist = dist;
            bestIdx = idx;
          }
        });
        activatePractice(bestIdx);
      }

      /* 5-Stage Case Timeline + SVG Blueprint Stroke-Draw */
      timelines.forEach((section) => {
        const track = section.querySelector('.case-track');
        if (!track) return;
        const rect = track.getBoundingClientRect();
        const anchor = viewH * 0.64;
        const progress = clamp((anchor - rect.top) / Math.max(1, rect.height));
        section.style.setProperty('--timeline-progress', progress.toFixed(4));
        section.style.setProperty('--bp-offset', ((1 - progress) * 620).toFixed(1));
        section.querySelectorAll('[data-timeline-step]').forEach((step) => {
          step.dataset.active = String(step.getBoundingClientRect().top + 24 <= anchor);
        });
      });

      if (needsAnotherFrame && running) {
        ticking = true;
        window.requestAnimationFrame(update);
      }
    };

    const onScroll = () => {
      if (ticking || !running) return;
      ticking = true;
      window.requestAnimationFrame(update);
    };

    const start = () => {
      if (running) return;
      running = true;
      root.classList.add('motion');
      preloadScrubVideos();
      ambientVideos.forEach((video) => {
        video.play().catch(() => {});
      });
      document.querySelectorAll('[data-reveal-group]').forEach((group) => {
        [...group.children].forEach((child, index) => {
          const target = child.matches('[data-reveal]') ? child : child.querySelector('[data-reveal]');
          if (target) target.dataset.stagger = String(Math.min(index + 1, 6));
        });
      });
      observer = new IntersectionObserver((entries, self) => {
        entries.forEach((entry) => {
          if (!entry.isIntersecting) return;
          entry.target.dataset.revealed = 'true';
          self.unobserve(entry.target);
        });
      }, {rootMargin: '0px 0px -6% 0px', threshold: 0.04});
      reveals.forEach((element) => observer.observe(element));
      window.addEventListener('scroll', onScroll, {passive: true});
      window.addEventListener('resize', onScroll, {passive: true});
      window.addEventListener('orientationchange', onScroll, {passive: true});
      window.addEventListener('pointermove', onPointerMove, {passive: true});
      if (practiceCards.length) activatePractice(0);
      update();
      if (reveals.length) {
        window.setTimeout(() => {
          if (!running) return;
          const missedVisibleTarget = reveals.some((element) => {
            if (element.dataset.revealed === 'true') return false;
            const rect = element.getBoundingClientRect();
            return rect.top < window.innerHeight * 0.9 && rect.bottom > 0;
          });
          if (missedVisibleTarget) failOpen();
        }, OBSERVER_FALLBACK_MS);
      }
    };

    const stop = () => {
      running = false;
      if (observer) observer.disconnect();
      window.removeEventListener('scroll', onScroll);
      window.removeEventListener('resize', onScroll);
      window.removeEventListener('orientationchange', onScroll);
      window.removeEventListener('pointermove', onPointerMove);
      failOpen();
    };

    const applyPreference = () => {
      if (reduceMotion.matches) stop();
      else start();
    };

    if (typeof reduceMotion.addEventListener === 'function') reduceMotion.addEventListener('change', applyPreference);
    else if (typeof reduceMotion.addListener === 'function') reduceMotion.addListener(applyPreference);
    applyPreference();
  } catch (error) {
    failOpen();
  }
})();
