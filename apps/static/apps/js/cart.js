// 📦 Bắt sự kiện thêm sản phẩm vào giỏ
document.addEventListener('click', function (e) {
  if (e.target.classList.contains('update-cart')) {
    const productId = e.target.dataset.product?.trim();
    const action = e.target.dataset.action?.trim();

    if (!productId || !action) return;

    if (typeof user === 'undefined' || user === 'AnonymousUser') {
      alert('Bạn cần đăng nhập để thêm vào giỏ hàng.');
      return;
    }

    updateUserOrder(productId, action, false); // Không reload ở đây
  }
});

// ➕➖ Bắt sự kiện tăng/giảm số lượng
document.addEventListener('click', function (e) {
  if (e.target.classList.contains('quantity')) {
    const productId = e.target.dataset.product?.trim();
    const action = e.target.dataset.action?.trim();

    if (!productId || !action) return;

    if (typeof user === 'undefined' || user === 'AnonymousUser') {
      alert('Bạn cần đăng nhập để cập nhật số lượng.');
      return;
    }

    updateUserOrder(productId, action, true); // Reload sau khi xử lý
  }
});

// 🚀 Hàm gửi yêu cầu cập nhật giỏ hàng
function updateUserOrder(productId, action, shouldReload = false) {
  fetch('/update_item/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-CSRFToken': csrftoken,
    },
    body: JSON.stringify({ productId, action })
  })
  .then(response => response.json())
  .then(data => {
    console.log('📦 Phản hồi:', data);

    // 👉 Cập nhật số lượng hiển thị trên biểu tượng giỏ hàng
    const cartCount = document.querySelector('.cart-count');
    if (cartCount && typeof data.cart_total !== 'undefined') {
      cartCount.textContent = data.cart_total;
    }

    // 🌟 Hiện toast mượt mà
    showToast('✅ Đã cập nhật giỏ hàng!');

    // 🔁 Nếu cần reload, chờ 500ms để toast hiển thị trước
    if (shouldReload) {
      setTimeout(() => location.reload(), 500);
    }
  })
  .catch(error => {
    console.error('❌ Lỗi:', error);
    alert('Đã xảy ra lỗi, thử lại sau bạn nhé!');
  });
}

// 🍞 Hàm hiện thông báo nhỏ dạng toast
function showToast(message) {
  const toast = document.createElement('div');
  toast.textContent = message;
  toast.style.position = 'fixed';
  toast.style.bottom = '20px';
  toast.style.right = '20px';
  toast.style.padding = '10px 16px';
  toast.style.backgroundColor = '#198754';
  toast.style.color = '#fff';
  toast.style.borderRadius = '6px';
  toast.style.zIndex = '9999';
  toast.style.boxShadow = '0 2px 6px rgba(0,0,0,0.2)';
  toast.style.fontSize = '14px';
  document.body.appendChild(toast);
  setTimeout(() => toast.remove(), 3000);
}