// ======================================
// Library Management System Script
// ======================================

// Page Loaded
window.onload = function () {
    console.log("Library Management System Loaded Successfully");
};

// ======================================
// Issue Book Confirmation
// ======================================

function confirmIssue() {

    return confirm(
        "Do you want to issue this book?"
    );

}

// ======================================
// Return Book Confirmation
// ======================================

function confirmReturn() {

    return confirm(
        "Do you want to return this book?"
    );

}

// ======================================
// Logout Confirmation
// ======================================

function confirmLogout() {

    return confirm(
        "Are you sure you want to logout?"
    );

}

// ======================================
// Delete Book Confirmation (Admin)
// ======================================

function confirmDeleteBook() {

    return confirm(
        "Do you want to delete this book?"
    );

}

// ======================================
// Add Book Validation
// ======================================

function validateBookForm() {

    let bookName =
        document.getElementById("book_name").value.trim();

    let authorName =
        document.getElementById("author_name").value.trim();

    let copies =
        document.getElementById("copies").value.trim();

    if (
        bookName === "" ||
        authorName === "" ||
        copies === ""
    ) {

        alert(
            "Please fill all book details."
        );

        return false;
    }

    if (parseInt(copies) <= 0) {

        alert(
            "Copies must be greater than 0."
        );

        return false;
    }

    return true;
}

// ======================================
// Search Books
// ======================================

function searchBooks() {

    let input =
        document.getElementById("searchInput");

    if (!input) return;

    let filter =
        input.value.toUpperCase();

    let table =
        document.getElementById("booksTable");

    if (!table) return;

    let tr =
        table.getElementsByTagName("tr");

    for (let i = 1; i < tr.length; i++) {

        let td1 =
            tr[i].getElementsByTagName("td")[1];

        let td2 =
            tr[i].getElementsByTagName("td")[2];

        if (td1 || td2) {

            let txtValue1 =
                td1.textContent || td1.innerText;

            let txtValue2 =
                td2.textContent || td2.innerText;

            if (
                txtValue1.toUpperCase().indexOf(filter) > -1 ||
                txtValue2.toUpperCase().indexOf(filter) > -1
            ) {

                tr[i].style.display = "";

            } else {

                tr[i].style.display = "none";
            }
        }
    }
}

// ======================================
// Auto Hide Success Messages
// ======================================

setTimeout(function () {

    let msg =
        document.getElementById("message");

    if (msg) {

        msg.style.display = "none";
    }

}, 3000);

// ======================================
// Current Date and Time
// ======================================

function updateDateTime() {

    let element =
        document.getElementById("datetime");

    if (!element) return;

    let now = new Date();

    element.innerHTML =
        now.toLocaleString();
}

setInterval(updateDateTime, 1000);

// ======================================
// Scroll to Top Button
// ======================================

window.onscroll = function () {

    let btn =
        document.getElementById("topBtn");

    if (!btn) return;

    if (
        document.body.scrollTop > 100 ||
        document.documentElement.scrollTop > 100
    ) {

        btn.style.display = "block";

    } else {

        btn.style.display = "none";
    }
};

function topFunction() {

    document.body.scrollTop = 0;
    document.documentElement.scrollTop = 0;

}