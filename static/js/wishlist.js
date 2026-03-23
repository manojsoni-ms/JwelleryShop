/**
 * wishlist.js — Pooja Jewellers
 * Manages wishlist using localStorage (no login required).
 * Exposes: toggleWishlist(), openWishlistDrawer(), closeWishlistDrawer()
 */

const WISHLIST_KEY = 'pj_wishlist';

// ── Storage helpers ─────────────────────────────────────────────────
function getWishlist() {
  try {
    return JSON.parse(localStorage.getItem(WISHLIST_KEY)) || [];
  } catch {
    return [];
  }
}

function saveWishlist(items) {
  localStorage.setItem(WISHLIST_KEY, JSON.stringify(items));
}

function isInWishlist(productId) {
  return getWishlist().some((item) => item.id === String(productId));
}

// ── Core toggle ─────────────────────────────────────────────────────
function toggleWishlist(event, productId, productName, productImage, productPrice) {
  if (event) {
    event.preventDefault();
    event.stopPropagation();
  }

  const id = String(productId);
  let wishlist = getWishlist();
  const idx = wishlist.findIndex((item) => item.id === id);

  if (idx === -1) {
    wishlist.push({ id, name: productName, image: productImage, price: productPrice });
    showWishlistToast(`"${productName}" added to wishlist ❤️`);
  } else {
    wishlist.splice(idx, 1);
    showWishlistToast(`"${productName}" removed from wishlist`);
  }

  saveWishlist(wishlist);
  updateAllWishlistButtons();
  updateWishlistCount();
  if (document.getElementById('wishlist-drawer')?.classList.contains('translate-x-0')) {
    renderWishlistItems();
  }
}

// ── Update all wishlist button states on page ──────────────────────
function updateAllWishlistButtons() {
  document.querySelectorAll('.wishlist-btn[data-product-id]').forEach((btn) => {
    const inList = isInWishlist(btn.dataset.productId);
    btn.classList.toggle('active', inList);
    const svg = btn.querySelector('svg');
    if (svg) {
      svg.style.fill   = inList ? '#ef4444' : 'none';
      svg.style.stroke = inList ? '#ef4444' : 'currentColor';
      svg.style.color  = inList ? '#ef4444' : '';
    }
  });
}

// ── Update count badge in navbar ───────────────────────────────────
function updateWishlistCount() {
  const count = getWishlist().length;
  const badge = document.getElementById('wishlist-count');
  if (!badge) return;
  badge.textContent = count;
  badge.classList.toggle('hidden', count === 0);
}

// ── Render wishlist items in the drawer ───────────────────────────
function renderWishlistItems() {
  const container = document.getElementById('wishlist-items');
  if (!container) return;

  const items = getWishlist();

  if (!items.length) {
    container.innerHTML = `
      <div class="text-center py-10">
        <div class="text-5xl mb-3">💍</div>
        <p class="text-gray-500 dark:text-gray-400 text-sm">Your wishlist is empty</p>
        <a href="/products/" class="text-gold-600 dark:text-gold-400 text-sm hover:underline mt-2 inline-block">Browse collection →</a>
      </div>
    `;
    return;
  }

  container.innerHTML = items.map((item) => `
    <div class="flex items-center gap-3 p-3 rounded-xl bg-gray-50 dark:bg-gray-800 group">
      <div class="w-14 h-14 rounded-xl overflow-hidden bg-gold-50 dark:bg-gray-700 flex-shrink-0">
        ${item.image
          ? `<img src="${item.image}" alt="${escapeHtml(item.name)}" class="w-full h-full object-cover" loading="lazy" />`
          : '<div class="w-full h-full flex items-center justify-center text-2xl">💍</div>'
        }
      </div>
      <div class="flex-1 min-w-0">
        <p class="text-sm font-semibold text-gray-900 dark:text-white truncate">${escapeHtml(item.name)}</p>
        <p class="text-xs text-gold-600 dark:text-gold-400 font-medium">${escapeHtml(item.price)}</p>
      </div>
      <button
        onclick="removeFromWishlist('${item.id}')"
        class="p-1.5 rounded-full text-gray-400 hover:text-red-500 hover:bg-red-50 dark:hover:bg-red-900/20 transition-colors opacity-0 group-hover:opacity-100"
        title="Remove from wishlist">
        ✕
      </button>
    </div>
  `).join('');
}

function removeFromWishlist(productId) {
  let wishlist = getWishlist();
  wishlist = wishlist.filter((item) => item.id !== String(productId));
  saveWishlist(wishlist);
  renderWishlistItems();
  updateAllWishlistButtons();
  updateWishlistCount();
}

// ── Drawer open/close ─────────────────────────────────────────────
function openWishlistDrawer() {
  const drawer  = document.getElementById('wishlist-drawer');
  const overlay = document.getElementById('wishlist-overlay');
  if (!drawer) return;

  renderWishlistItems();
  drawer.classList.remove('translate-x-full');
  drawer.classList.add('translate-x-0');
  overlay?.classList.remove('hidden');
  document.body.style.overflow = 'hidden';
}

function closeWishlistDrawer() {
  const drawer  = document.getElementById('wishlist-drawer');
  const overlay = document.getElementById('wishlist-overlay');
  if (!drawer) return;

  drawer.classList.add('translate-x-full');
  drawer.classList.remove('translate-x-0');
  overlay?.classList.add('hidden');
  document.body.style.overflow = '';
}

// ── Toast notification ────────────────────────────────────────────
function showWishlistToast(message) {
  const toast = document.createElement('div');
  toast.className = [
    'fixed bottom-24 right-6 z-[100]',
    'px-4 py-3 rounded-xl shadow-lg text-sm font-medium',
    'bg-gray-900 dark:bg-gray-800 text-white',
    'border border-gold-500/30',
    'transform translate-y-2 opacity-0',
    'transition-all duration-300',
  ].join(' ');
  toast.textContent = message;
  document.body.appendChild(toast);

  requestAnimationFrame(() => {
    toast.style.transform = 'translateY(0)';
    toast.style.opacity   = '1';
  });

  setTimeout(() => {
    toast.style.transform = 'translateY(8px)';
    toast.style.opacity   = '0';
    setTimeout(() => toast.remove(), 300);
  }, 2500);
}

// ── Utility ──────────────────────────────────────────────────────
function escapeHtml(str) {
  const div = document.createElement('div');
  div.appendChild(document.createTextNode(str || ''));
  return div.innerHTML;
}

// ── Init on DOMContentLoaded ──────────────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
  updateAllWishlistButtons();
  updateWishlistCount();
});
