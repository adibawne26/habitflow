document.addEventListener("DOMContentLoaded", function () {

    document.querySelectorAll(".complete-button").forEach(button => {

        button.addEventListener("click", function () {

            const habitId = button.dataset.habitId;

            fetch(`/habit/${habitId}/complete/`, {
                method: "POST",
                headers: {
                    "X-CSRFToken": getCookie("csrftoken")
                }
            })
            .then(response => response.json())
            .then(data => {

                if (data.error) {
                    alert(data.error);
                    return;
                }

                if (data.completed) {

                    button.innerText = "✓ Completed Today";
                    button.classList.add("completed");

                } else {

                    button.innerText = "Complete Today";
                    button.classList.remove("completed");

                }

            });

        });

    });

});


function getCookie(name) {

    let cookieValue = null;

    if (document.cookie && document.cookie !== "") {

        const cookies = document.cookie.split(";");

        for (let cookie of cookies) {

            cookie = cookie.trim();

            if (cookie.startsWith(name + "=")) {
                cookieValue = decodeURIComponent(
                    cookie.substring(name.length + 1)
                );
                break;
            }

        }

    }

    return cookieValue;
}