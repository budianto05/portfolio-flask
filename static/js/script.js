document.addEventListener("DOMContentLoaded", () => {
    // ===== Hamburger Menu =====
    const toggle = document.getElementById("menuToggle");
    const menu = document.getElementById("navMenu");

    if (toggle && menu) {
        toggle.addEventListener("click", () => {
            menu.classList.toggle("active");
        });
    }

    // ===== Animate on Scroll / Force Active =====
    const animateElements = document.querySelectorAll('.animate-on-scroll');
    animateElements.forEach(el => {
        el.classList.add('active'); // langsung tampil
    });
});

