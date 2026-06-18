// FullVideo — Main JS

function openSub(card) {
  var title = card.getAttribute('data-title') || '';
  var el = document.getElementById('modalVideoTitle');
  if (el) {
    el.textContent = title ? '"' + title + '" dekhne ke liye subscribe karo' : 'Yeh video sirf subscribers ke liye hai';
  }
  document.getElementById('subModal').classList.add('open');
  document.body.style.overflow = 'hidden';
}

function showSubscribeModal() {
  var el = document.getElementById('modalVideoTitle');
  if (el) el.textContent = 'Saare videos dekhne ke liye subscribe karo';
  document.getElementById('subModal').classList.add('open');
  document.body.style.overflow = 'hidden';
}

function closeModal() {
  document.getElementById('subModal').classList.remove('open');
  document.body.style.overflow = '';
}

function filterCat(btn, cat) {
  document.querySelectorAll('.cat-btn').forEach(function(b) {
    b.classList.remove('active');
  });
  btn.classList.add('active');
  document.querySelectorAll('.video-card').forEach(function(card) {
    card.style.display = (cat === 'All' || card.getAttribute('data-category') === cat) ? '' : 'none';
  });
}

document.addEventListener('DOMContentLoaded', function() {
  var overlay = document.getElementById('subModal');
  if (overlay) {
    overlay.addEventListener('click', function(e) {
      if (e.target === overlay) closeModal();
    });
  }
  document.addEventListener('keydown', function(e) {
    if (e.key === 'Escape') closeModal();
  });
});