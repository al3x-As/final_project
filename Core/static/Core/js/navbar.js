// 1. Select DOM elements
const navbarToggle = document.querySelector(".navbar-toggle");
const navbarMenu = document.querySelector(".navbar-menu");
const themeToggle = document.querySelector(".dark-lightmode");
const navLinks = document.querySelectorAll(".navbar-menu li a");

// 2. Apply Saved Theme on Page Load
function loadSavedTheme() {
    const savedTheme = localStorage.getItem("theme");

    if (savedTheme === "dark") {
        document.body.classList.add("dark");
    } else {
        document.body.classList.remove("dark");
    }
}

// 3. Dark / Light Mode Toggle + Save to localStorage
function toggleDarkMode() {
    document.body.classList.toggle("dark");

    if (document.body.classList.contains("dark")) {
        localStorage.setItem("theme", "dark");
    } else {
        localStorage.setItem("theme", "light");
    }
}

themeToggle.addEventListener("click", toggleDarkMode);

// 4. Mobile Navbar Toggle
function toggleMobileMenu() {
    navbarToggle.classList.toggle("active");
    navbarMenu.classList.toggle("active");
}

navbarToggle.addEventListener("click", toggleMobileMenu);

// 5. Highlight the Active Page Link
function setActiveLink() {
    const currentPath = window.location.pathname;

    navLinks.forEach(function(link) {
        link.classList.remove("active");

        if (link.getAttribute("href") === currentPath) {
            link.classList.add("active");
        }
    });
}

// Run when the script loads
loadSavedTheme();
setActiveLink();