// 1. Grab DOM elements using querySelector and querySelectorAll
const navbarToggle = document.querySelector(".navbar-toggle");
const navbarMenu = document.querySelector(".navbar-menu");
const themeToggle = document.querySelector(".dark-lightmode");
const navLinks = document.querySelectorAll(".navbar-menu li a");
const dropdownButtons = document.querySelectorAll(".dropdown-toggle-btn");
const dropdowns = document.querySelectorAll(".nav-dropdown");

// 2. Apply Saved Theme on Page Load
function loadSavedTheme() {
    const savedTheme = localStorage.getItem("theme");

    if (savedTheme === "dark") {
        document.body.classList.add("dark");
    } else {
        document.body.classList.remove("dark");
    }
}

// 3. Dark / Light Mode Toggle
function toggleDarkMode() {
    document.body.classList.toggle("dark");

    if (document.body.classList.contains("dark")) {
        localStorage.setItem("theme", "dark");
    } else {
        localStorage.setItem("theme", "light");
    }
}

// 4. Mobile Navbar Toggle
function toggleMobileMenu() {
    navbarToggle.classList.toggle("active");
    navbarMenu.classList.toggle("active");
}

// 5. Highlight the Active Page Link
function setActiveLink() {
    const currentPath = window.location.pathname;

    navLinks.forEach(function (link) {
        link.classList.remove("active");

        if (link.getAttribute("href") === currentPath) {
            link.classList.add("active");
        }
    });
}

// 6. Close all open dropdown menus
function closeAllDropdowns() {
    dropdowns.forEach(function (dropdown) {
        dropdown.classList.remove("open");
    });
}

// 7. Toggle the clicked arrow's dropdown
function setupDropdowns() {
    dropdownButtons.forEach(function (btn) {
        btn.addEventListener("click", function (event) {
            event.stopPropagation();

            // Find the parent <li class="nav-dropdown">
            const currentDropdown = btn.closest(".nav-dropdown");
            const wasOpen = currentDropdown.classList.contains("open");

            closeAllDropdowns();

            if (!wasOpen) {
                currentDropdown.classList.add("open");
            }
        });
    });
}

// 8. Event Listeners
themeToggle.addEventListener("click", toggleDarkMode);
navbarToggle.addEventListener("click", toggleMobileMenu);
document.addEventListener("click", closeAllDropdowns);

// 9. Run on Page Load
loadSavedTheme();
setActiveLink();
setupDropdowns();