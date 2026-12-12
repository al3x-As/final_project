//finds inm the html all the elements inside '' and store them in a variable
const navbarToggle = document.querySelector(".navbar-toggle");
const navbarMenu = document.querySelector(".navbar-menu");
const navLinks = document.querySelectorAll(".navbar-menu li a");
const dropdownButtons = document.querySelectorAll(".dropdown-toggle-btn");
const dropdowns = document.querySelectorAll(".nav-dropdown");
const themeToggle = document.querySelector(".dark-lightmode");


if (localStorage.getItem("dark") === "active") {
    document.body.classList.add("dark");
    themeToggle.classList.add("active");
}

themeToggle.onclick = function () {
    themeToggle.classList.toggle("active");
    document.body.classList.toggle("dark");

    if (document.body.classList.contains("dark")) {
        localStorage.setItem("dark", "active");
    } else {
        localStorage.removeItem("dark");
    }
};


function toggleMobileMenu() {
    navbarToggle.classList.toggle("active");
    navbarMenu.classList.toggle("active");
}

// 4. Highlight the Active Page Link
function setActiveLink() {
    const currentPath = window.location.pathname;

    navLinks.forEach(function (link) {
        link.classList.remove("active");

        if (link.getAttribute("href") === currentPath) {
            link.classList.add("active");
        }
    });
}


function closeAllDropdowns() {
    dropdowns.forEach(function (dropdown) {
        dropdown.classList.remove("open");
    });
}


function setupDropdowns() {
    dropdownButtons.forEach(function (btn) {
        btn.addEventListener("click", function (event) {
            event.stopPropagation();

            const currentDropdown = btn.closest(".nav-dropdown");
            const wasOpen = currentDropdown.classList.contains("open");

            closeAllDropdowns();

            if (!wasOpen) {
                currentDropdown.classList.add("open");
            }
        });
    });
}


navbarToggle.addEventListener("click", toggleMobileMenu);
document.addEventListener("click", closeAllDropdowns);


setActiveLink();
setupDropdowns();