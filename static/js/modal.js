/**
 * modal.js — Pooja Jewellers
 * Quick View modal — fetches product data via AJAX and renders in a popup.
 * No page reload, no extra dependencies.
 */

const QUICK_VIEW_API = '/api/quick-view/'; // must match URL in shop/urls.py

// ── Open modal ────────────────────────────────────────────────────
async function openQuickView(slug) {
  const modal   = document.getElementById('quick-view-modal');
  const content = document.getElementById('quick-view-content');

  if (!modal || !content) return;

  // Show modal with loading state
  modal.classList.remove('hidden');
  document.body.style.overflow = 'hidden';
  content.innerHTML = `
    <div class="flex items-center justify-center h-48">
      <div class="w-10 h-10 border-4 border-gold-200 border-t-gold-500 rounded-full animate-spin"></div>
    </div>
  `;

  try {
    const response = await fetch(`${QUICK_VIEW_API}${slug}/`);
    if (!response.ok) throw new Error('Product not found');
    const product = await response.json();
    renderQuickView(product);
  } catch (err) {
    content.innerHTML = `
      <div class="text-center py-10">
        <p class="text-gray-500 dark:text-gray-400">Failed to load product details.</p>
        <button onclick="closeQuickView()" class="mt-4 text-gold-600 hover:underline text-sm">Close</button>
      </div>
    `;
  }
}

// ── Render product in modal ────────────────────────────────────────
function renderQuickView(product) {
  const content = document.getElementById('quick-view-content');
  if (!content) return;

  const imageHtml = product.image
    ? `<img src="${escapeHtml(product.image)}" alt="${escapeHtml(product.name)}"
            class="w-full h-full object-cover rounded-xl" loading="lazy" />`
    : `<div class="w-full h-full flex items-center justify-center bg-gradient-to-br from-gold-50 to-amber-50 dark:from-gray-800 dark:to-gray-900 rounded-xl">
         <span class="text-6xl opacity-30">💍</span>
       </div>`;

  content.innerHTML = `
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-6">

      <!-- Image -->
      <div class="aspect-square rounded-xl overflow-hidden bg-gray-100 dark:bg-gray-800">
        ${imageHtml}
      </div>

      <!-- Details -->
      <div class="flex flex-col justify-between py-1">
        <div>
          <!-- Badges -->
          <div class="flex flex-wrap gap-2 mb-3">
            ${product.metal ? `<span class="px-2 py-0.5 rounded-full text-xs font-medium text-white bg-yellow-600">${escapeHtml(product.metal)}</span>` : ''}
            ${product.category ? `<span class="px-2 py-0.5 rounded-full text-xs font-medium bg-gold-100 dark:bg-gold-900/30 text-gold-800 dark:text-gold-300">${escapeHtml(product.category)}</span>` : ''}
          </div>

          <h2 class="font-serif text-xl font-bold text-gray-900 dark:text-white mb-2 leading-tight">
            ${escapeHtml(product.name)}
          </h2>

          <p class="text-2xl font-bold text-gray-900 dark:text-white mb-4">${escapeHtml(product.price)}</p>

          <p class="text-sm text-gray-600 dark:text-gray-400 leading-relaxed mb-4">
            ${escapeHtml(product.short_description || product.description.slice(0, 200) + (product.description.length > 200 ? '…' : ''))}
          </p>

          ${product.weight ? `<p class="text-xs text-gray-500 dark:text-gray-400 mb-4">Weight: <strong>${escapeHtml(product.weight)}</strong></p>` : ''}
        </div>

        <!-- Actions -->
        <div class="flex flex-col gap-3">
          <a href="/products/${escapeHtml(product.slug)}/"
             class="block w-full text-center py-3 rounded-xl bg-gray-100 dark:bg-gray-800 text-gray-900 dark:text-white font-semibold hover:bg-gray-200 dark:hover:bg-gray-700 transition-colors text-sm">
            View Full Details →
          </a>
          <a href="/contact/?product=${escapeHtml(product.slug)}"
             class="block w-full text-center py-3 rounded-xl bg-gold-500 hover:bg-gold-600 text-white font-semibold transition-colors text-sm shadow-gold">
            Enquire Now
          </a>
        </div>
      </div>
    </div>
  `;
}

// ── Close modal ───────────────────────────────────────────────────
function closeQuickView() {
  const modal = document.getElementById('quick-view-modal');
  if (!modal) return;
  modal.classList.add('hidden');
  document.body.style.overflow = '';
}

// ── Keyboard close ────────────────────────────────────────────────
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') {
    const modal = document.getElementById('quick-view-modal');
    if (modal && !modal.classList.contains('hidden')) {
      closeQuickView();
    }
  }
});

// ── Utility ──────────────────────────────────────────────────────
function escapeHtml(str) {
  if (str === null || str === undefined) return '';
  const div = document.createElement('div');
  div.appendChild(document.createTextNode(String(str)));
  return div.innerHTML;
}
