document.addEventListener('DOMContentLoaded', () => {
    const toggleBtn = document.querySelector('.navbar-toggle');
    const navMenu = document.querySelector('.navbar-menu');
    const themeToggle = document.querySelector('.dark-lightmode');
    const navLinks = document.querySelectorAll('.navbar-menu li a');

    // 1. Burger menu toggle (adds/removes .active on button and menu)
    if (toggleBtn && navMenu) {
        toggleBtn.addEventListener('click', () => {
            toggleBtn.classList.toggle('active');
            navMenu.classList.toggle('active');
        });
    }

    // 2. Dark / Light mode (applies saved theme and toggles body.dark)
    if (localStorage.getItem('theme') === 'dark') {
        document.body.classList.add('dark');
    }

    if (themeToggle) {
        themeToggle.addEventListener('click', () => {
            document.body.classList.toggle('dark');
            const isDark = document.body.classList.contains('dark');
            localStorage.setItem('theme', isDark ? 'dark' : 'light');
        });
    }

    // 3. Active link indicator (matches current URL path)
    const currentPath = window.location.pathname;
    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });
});