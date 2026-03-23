/**
 * filters.js — Pooja Jewellers
 * Client-side product filtering WITHOUT page reload.
 * Works by hiding/showing product cards in the grid.
 *
 * Strategy:
 *   - Each .product-card has data-category, data-metal, data-occasion attrs.
 *   - Filter radios update the active filter state.
 *   - matchesFilters() checks each card against all active filters.
 *   - Runs instantly — no network requests.
 */

(function initFilters() {
  'use strict';

  // ── State ─────────────────────────────────────────────────────────
  const state = {
    metal:    '',
    category: '',
    occasion: '',
    search:   '',
  };

  // ── Elements ──────────────────────────────────────────────────────
  const grid         = document.getElementById('products-grid');
  const countEl      = document.getElementById('product-count');
  const resetBtn     = document.getElementById('reset-filters');
  const searchInput  = document.getElementById('search-input');
  const loadingEl    = document.getElementById('filter-loading');

  if (!grid) return; // Not on products page

  const cards = () => grid.querySelectorAll('.product-card');

  // ── Read initial state from URL ────────────────────────────────────
  const urlParams = new URLSearchParams(window.location.search);
  state.metal    = urlParams.get('metal') || '';
  state.category = urlParams.get('category') || '';
  state.occasion = urlParams.get('occasion') || '';
  state.search   = urlParams.get('q') || '';

  // ── Filter Logic ──────────────────────────────────────────────────
  function matchesFilters(card) {
    const cardCategory = (card.dataset.category || '').toLowerCase();
    const cardMetal    = (card.dataset.metal || '').toLowerCase();
    const cardOccasion = (card.dataset.occasion || '').toLowerCase();
    const cardText     = card.innerText.toLowerCase();

    if (state.metal    && cardMetal    !== state.metal.toLowerCase())    return false;
    if (state.category && cardCategory !== state.category.toLowerCase()) return false;
    if (state.occasion && cardOccasion !== state.occasion.toLowerCase()) return false;
    if (state.search   && !cardText.includes(state.search.toLowerCase())) return false;

    return true;
  }

  function applyFilters() {
    let visible = 0;

    cards().forEach((card) => {
      const matches = matchesFilters(card);
      // Animate out/in
      if (matches) {
        card.style.display = '';
        requestAnimationFrame(() => {
          card.style.opacity = '1';
          card.style.transform = 'translateY(0)';
        });
        visible++;
      } else {
        card.style.opacity = '0';
        card.style.transform = 'translateY(10px)';
        setTimeout(() => {
          if (!matchesFilters(card)) card.style.display = 'none';
        }, 200);
      }
    });

    if (countEl) countEl.textContent = visible;

    // Show empty state
    let emptyState = grid.querySelector('.empty-state');
    if (visible === 0) {
      if (!emptyState) {
        emptyState = document.createElement('div');
        emptyState.className = 'empty-state col-span-full py-20 text-center';
        emptyState.innerHTML = `
          <div class="text-5xl mb-4">💍</div>
          <h3 class="font-serif text-xl text-gray-500 dark:text-gray-400">No products found</h3>
          <p class="text-sm text-gray-400 mt-2">Try adjusting your filters</p>
        `;
        grid.appendChild(emptyState);
      }
      emptyState.style.display = '';
    } else if (emptyState) {
      emptyState.style.display = 'none';
    }

    updateURL();
    updateActiveBadges();
  }

  // ── Update URL silently (for shareable filter links) ──────────────
  function updateURL() {
    const params = new URLSearchParams();
    if (state.metal)    params.set('metal', state.metal);
    if (state.category) params.set('category', state.category);
    if (state.occasion) params.set('occasion', state.occasion);
    if (state.search)   params.set('q', state.search);

    const newURL = params.toString()
      ? `${window.location.pathname}?${params.toString()}`
      : window.location.pathname;

    window.history.replaceState({}, '', newURL);
  }

  // ── Update active badges above grid ───────────────────────────────
  function updateActiveBadges() {
    const badgesContainer = document.getElementById('active-filter-badges');
    if (!badgesContainer) return;

    const hasFilters = state.metal || state.category || state.occasion || state.search;
    badgesContainer.classList.toggle('hidden', !hasFilters);
    badgesContainer.innerHTML = '';

    if (state.metal) {
      badgesContainer.appendChild(createBadge(state.metal, 'metal'));
    }
    if (state.category) {
      badgesContainer.appendChild(createBadge(state.category, 'category'));
    }
    if (state.occasion) {
      badgesContainer.appendChild(createBadge(state.occasion, 'occasion'));
    }
    if (state.search) {
      badgesContainer.appendChild(createBadge(`"${state.search}"`, 'search'));
    }
  }

  function createBadge(label, type) {
    const span = document.createElement('span');
    span.className = 'filter-badge';
    span.textContent = `${label} ✕`;
    span.addEventListener('click', () => {
      state[type] = '';
      syncRadiosToState();
      if (type === 'search' && searchInput) searchInput.value = '';
      applyFilters();
    });
    return span;
  }

  // ── Sync radio checked states to match current state ──────────────
  function syncRadiosToState() {
    ['metal', 'category', 'occasion'].forEach((filterType) => {
      const radios = document.querySelectorAll(`input[name="${filterType}-filter"]`);
      radios.forEach((radio) => {
        radio.checked = radio.value === state[filterType];
        const chip = radio.nextElementSibling;
        if (chip) {
          chip.classList.toggle('filter-chip-active', radio.checked);
        }
      });
    });
  }

  // ── Attach filter radio listeners ─────────────────────────────────
  function attachFilterListeners() {
    ['metal', 'category', 'occasion'].forEach((filterType) => {
      const radios = document.querySelectorAll(`input[name="${filterType}-filter"]`);
      radios.forEach((radio) => {
        radio.addEventListener('change', () => {
          state[filterType] = radio.value;

          // Update chip active classes
          radios.forEach((r) => {
            const chip = r.nextElementSibling;
            if (chip) chip.classList.toggle('filter-chip-active', r.checked);
          });

          applyFilters();
        });
      });
    });
  }

  // ── Search input with debounce ─────────────────────────────────────
  let searchTimer;
  searchInput?.addEventListener('input', () => {
    clearTimeout(searchTimer);
    searchTimer = setTimeout(() => {
      state.search = searchInput.value.trim();
      applyFilters();
    }, 250);
  });

  // ── Reset button ──────────────────────────────────────────────────
  resetBtn?.addEventListener('click', () => {
    state.metal    = '';
    state.category = '';
    state.occasion = '';
    state.search   = '';
    if (searchInput) searchInput.value = '';
    syncRadiosToState();
    applyFilters();
  });

  // ── Init ──────────────────────────────────────────────────────────
  attachFilterListeners();
  syncRadiosToState();

  // Only apply client-side filtering if there are no server-side pagination pages
  // (i.e., all products are on this page — indicated by no pagination showing)
  const hasPagination = document.querySelector('.pagination-btn');
  if (!hasPagination) {
    applyFilters();
  }

})();
