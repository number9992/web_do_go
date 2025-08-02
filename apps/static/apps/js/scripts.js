<script>
  let currentSlide = 0;
  const slides = document.querySelectorAll('.slide');
  const slideTrack = document.querySelector('.slider-track');

  function showSlide(index) {
    slideTrack.style.transform = `translateX(-${index * 100}%)`;
  }

  setInterval(() => {
    currentSlide = (currentSlide + 1) % slides.length;
    showSlide(currentSlide);
  }, 3000); // Chuyển slide mỗi 3 giây
</script>


document.addEventListener('click', function(e) {
  if (e.target.closest('.pagination a')) {
    e.preventDefault();
    const url = e.target.getAttribute('href');
    fetch(url, {
      headers: {
        'X-Requested-With': 'XMLHttpRequest'
      }
    })
    .then(response => response.text())
    .then(html => {
      document.querySelector('.product-grid').innerHTML = html;
    });
  }
});
<script>
document.addEventListener("DOMContentLoaded", function () {
  const productContainer = document.getElementById("product-list");

  // Hàm tải sản phẩm theo category và page
  function loadProducts(category, page = 1) {
    fetch(`/category/?category=${category}&page=${page}`, {
      headers: { "X-Requested-With": "XMLHttpRequest" }
    })
    .then(res => res.json())
    .then(data => {
      productContainer.innerHTML = data.html;
      rebindPagination(category);
    });
  }

  // Gắn sự kiện click cho nút category
  document.querySelectorAll(".category-tabs button").forEach(tab => {
    tab.addEventListener("click", function () {
      const category = this.dataset.category || "all";
      loadProducts(category, 1);
    });
  });

  // Gắn sự kiện click cho nút phân trang sau khi HTML load xong
  function rebindPagination(category) {
    productContainer.querySelectorAll(".pagination a").forEach(link => {
      link.addEventListener("click", function (e) {
        e.preventDefault(); // ✨ CHẶN RELOAD ✨
        const page = this.dataset.page;
        loadProducts(category, page);
      });
    });
  }

  // Bắt đầu lần đầu với tất cả sản phẩm
  loadProducts("all");
});
</script>


<script>
function changeImage(element) {
  const mainImage = document.getElementById('mainImage');
  mainImage.src = element.src;

  // Loại bỏ trạng thái active từ các thumbnail khác
  document.querySelectorAll('.thumbnail').forEach(img => img.classList.remove('active'));

  // Thêm trạng thái active cho thumbnail được chọn
  element.classList.add('active');
}
</script>


// search


