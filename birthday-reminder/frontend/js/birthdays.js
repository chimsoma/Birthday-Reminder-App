const form = document.getElementById("birthday-form");

const list = document.getElementById("birthday-list");

const feedback = document.getElementById("form-feedback");

const monthSelect = document.getElementById("birth-month");

const daySelect = document.getElementById("birth-date");

const idInput = document.getElementById("birthday-id");

const searchInput = document.getElementById("search");

let birthdayRecords = [];


// POPULATE BIRTH DATES

function populateDays(selectedDay = "") {

    const month = Number(monthSelect.value);

    const daysInMonth = month
        ? new Date(2000, month, 0).getDate()
        : 31;

    daySelect.innerHTML = '<option value="">Choose a day</option>';

    for (let day = 1; day <= daysInMonth; day++) {

        const option = document.createElement("option");

        option.value = day;

        option.textContent = day;

        if (Number(selectedDay) === day) {
            option.selected = true;
        }

        daySelect.appendChild(option);

    }

}

monthSelect.addEventListener("change", () => populateDays());


// DISPLAY FEEDBACK

function showFeedback(message, isError = false) {

    feedback.textContent = message;

    feedback.classList.toggle("error", isError);

}


// MONTH NAME

function monthName(month) {

    return new Date(2000, month - 1, 1)
        .toLocaleString("en", { month: "long" });

}


// PHOTOGRAPH URL

function photoUrl(path) {

    return path
        ? `/api/birthdays/photos/${encodeURIComponent(path)}`
        : "";

}


// DISPLAY BIRTHDAYS

function renderBirthdays(records) {

    list.replaceChildren();

    if (!records.length) {

        const empty = document.createElement("p");

        empty.className = "muted";

        empty.textContent =
            "No birthdays saved yet. Add the first one above.";

        list.appendChild(empty);

        return;

    }

    records.forEach(record => {

        const card = document.createElement("article");

        card.className = "birthday-card";


        const person = document.createElement("div");

        person.className = "person";


        const avatar = document.createElement("img");

        avatar.className = "avatar";

        avatar.alt = `${record.name}'s photograph`;

        if (record.photo_path) {

            avatar.src = photoUrl(record.photo_path);

        } else {

            avatar.src = "data:image/svg+xml," +
                encodeURIComponent(
                    '<svg xmlns="http://www.w3.org/2000/svg" width="58" height="58"><rect width="100%" height="100%" fill="#eeecf8"/><text x="50%" y="55%" text-anchor="middle" font-size="24" fill="#6957c8">🎂</text></svg>'
                );

        }


        const details = document.createElement("div");

        const name = document.createElement("h3");

        name.textContent = record.name;


        const dateText = document.createElement("p");

        dateText.textContent =
            `${monthName(record.birth_month)} ${record.birth_date}
            · Next: ${record.next_birthday}
            (${record.days_until} days)`;


        details.append(name, dateText);


        if (record.birthday_message) {

            const message = document.createElement("p");

            message.className = "message";

            message.textContent = record.birthday_message;

            details.appendChild(message);

        }


        person.append(avatar, details);


        // EDIT BUTTON

        const actions = document.createElement("div");

        actions.className = "card-actions";


        const edit = document.createElement("button");

        edit.className = "button secondary";

        edit.textContent = "Edit";

        edit.addEventListener("click", () => startEdit(record));


        // DELETE BUTTON

        const remove = document.createElement("button");

        remove.className = "button delete-button";

        remove.textContent = "Delete";

        remove.addEventListener("click", () => removeBirthday(record.id));


        actions.append(edit, remove);

        card.append(person, actions);

        list.appendChild(card);

    });

}


// RETRIEVE BIRTHDAYS

async function loadBirthdays() {

    list.textContent = "Loading birthdays...";

    try {

        const response = await fetch("/api/birthdays");

        if (!response.ok) {
            throw new Error("Could not load birthday records.");
        }

        birthdayRecords = await response.json();

        filterBirthdays();

    } catch (error) {

        list.textContent = error.message;

    }

}


// SEARCH BIRTHDAYS

function filterBirthdays() {

    const query = searchInput.value.trim().toLowerCase();

    renderBirthdays(
        birthdayRecords.filter(item =>
            item.name.toLowerCase().includes(query)
        )
    );

}

searchInput.addEventListener("input", filterBirthdays);


// SAVE OR UPDATE BIRTHDAY

form.addEventListener("submit", async event => {

    event.preventDefault();

    const id = idInput.value;

    const data = new FormData(form);

    const url = id
        ? `/api/birthdays/${id}`
        : "/api/birthdays";

    const method = id ? "PUT" : "POST";

    try {

        const response = await fetch(url, {
            method,
            body: data
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Could not save birthday.");
        }

        resetForm();

        showFeedback(id ? "Birthday updated." : "Birthday saved.");

        await loadBirthdays();

    } catch (error) {

        showFeedback(error.message, true);

    }

});


// EDIT BIRTHDAY

function startEdit(record) {

    idInput.value = record.id;

    document.getElementById("name").value = record.name;

    monthSelect.value = record.birth_month;

    populateDays(record.birth_date);

    document.getElementById("birthday-message").value =
        record.birthday_message || "";

    document.getElementById("photo").value = "";

    document.getElementById("form-heading").textContent =
        "Edit Birthday";

    document.getElementById("save-button").textContent =
        "Update Birthday";

    document.getElementById("cancel-edit").classList.remove("hidden");

    window.scrollTo({
        top: 0,
        behavior: "smooth"
    });

}


// RESET FORM

function resetForm() {

    form.reset();

    idInput.value = "";

    populateDays();

    document.getElementById("form-heading").textContent =
        "Add a Birthday";

    document.getElementById("save-button").textContent =
        "Save Birthday";

    document.getElementById("cancel-edit").classList.add("hidden");

}

document.getElementById("cancel-edit")
    .addEventListener("click", resetForm);


// DELETE BIRTHDAY

async function removeBirthday(id) {

    if (!window.confirm("Delete this birthday record?")) {
        return;
    }

    try {

        const response = await fetch(`/api/birthdays/${id}`, {
            method: "DELETE"
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Could not delete birthday.");
        }

        showFeedback("Birthday deleted.");

        await loadBirthdays();

    } catch (error) {

        showFeedback(error.message, true);

    }

}


// INITIALISE APPLICATION

populateDays();

loadBirthdays();