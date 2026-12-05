document.addEventListener("DOMContentLoaded", function () {

    const body = document.body;
    const themeToggle = document.getElementById("themeToggle");

    // LIGHT / DARK MODE
    const savedTheme = localStorage.getItem("edumanage-theme") || "light";

    body.setAttribute("data-theme", savedTheme);

    function updateThemeIcon() {
        const icon = themeToggle?.querySelector("i");

        if (!icon) return;

        if (body.getAttribute("data-theme") === "dark") {
            icon.className = "bi bi-sun-fill";
        } else {
            icon.className = "bi bi-moon-stars-fill";
        }
    }

    updateThemeIcon();

    themeToggle?.addEventListener("click", function () {

        const currentTheme = body.getAttribute("data-theme");

        const newTheme = currentTheme === "dark" ? "light" : "dark";

        body.setAttribute("data-theme", newTheme);

        localStorage.setItem("edumanage-theme", newTheme);

        updateThemeIcon();
    });


    // SIDEBAR
    const sidebar = document.getElementById("sidebar");
    const overlay = document.getElementById("sidebarOverlay");
    const openButton = document.getElementById("openSidebar");
    const closeButton = document.getElementById("closeSidebar");

    function openSidebar() {
        sidebar?.classList.add("show");
        overlay?.classList.add("show");
    }

    function closeSidebar() {
        sidebar?.classList.remove("show");
        overlay?.classList.remove("show");
    }

    openButton?.addEventListener("click", openSidebar);

    closeButton?.addEventListener("click", closeSidebar);

    overlay?.addEventListener("click", closeSidebar);

    // Close sidebar after selecting a menu item on mobile
    document.querySelectorAll(".menu-link").forEach(function (link) {
        link.addEventListener("click", function () {
            if (window.innerWidth <= 768) {
                closeSidebar();
            }
        });
    });

});