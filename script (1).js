document.addEventListener("DOMContentLoaded", function () {

    // Smooth button interaction

    const buttons = document.querySelectorAll("button");

    buttons.forEach(function (button) {

        button.addEventListener("click", function () {

            button.style.transform = "scale(0.98)";

            setTimeout(function () {
                button.style.transform = "";
            }, 100);

        });

    });


    // Application form confirmation

    const applicationForm =
        document.querySelector(".application-box form");

    if (applicationForm) {

        applicationForm.addEventListener("submit", function () {

            const button =
                applicationForm.querySelector(
                    ".submit-application"
                );

            if (button) {

                button.innerHTML =
                    "Submitting Application...";

                button.disabled = true;

            }

        });

    }


    // Job search

    const searchInput =
        document.querySelector(
            'input[name="search"]'
        );

    if (searchInput) {

        searchInput.addEventListener(
            "keydown",
            function (event) {

                if (event.key === "Enter") {

                    event.preventDefault();

                    searchInput.form.submit();

                }

            }
        );

    }

});