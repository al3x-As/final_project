//finds in the html all the elements inside '' and store them in a variable
const navbarToggle = document.querySelector(".navbar-toggle");
const navbarMenu = document.querySelector(".navbar-menu");
const navLinks = document.querySelectorAll(".navbar-menu li a");
const dropdownButtons = document.querySelectorAll(".dropdown-toggle-btn");
const dropdowns = document.querySelectorAll(".nav-dropdown");
const themeToggle = document.querySelector(".dark-lightmode");

//check in the localstorage if the item dark is active
if (localStorage.getItem("dark") === "active") {
    document.body.classList.add("dark"); //add css dark
    themeToggle.classList.add("active"); //add css for the btn
}

themeToggle.onclick = function () {
    themeToggle.classList.toggle("active"); //add or remove the css class active
    document.body.classList.toggle("dark"); //add or remove the css class dark

    //checks if body has the css class dark
    if (document.body.classList.contains("dark")) {
        localStorage.setItem("dark", "active"); //save active to localstorage
    } else {
        localStorage.removeItem("dark"); //remove active from localstorage
    }
};


function toggleMobileMenu() {
    navbarToggle.classList.toggle("active");
    navbarMenu.classList.toggle("active");
}

// Highlight the Active Page Link
function setActiveLink() {
    const currentPath = window.location.pathname; //gets the current page URL and save it 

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