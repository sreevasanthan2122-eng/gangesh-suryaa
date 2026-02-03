document.getElementById("voterForm").addEventListener("submit", function (e) {
    e.preventDefault();

    let name = document.getElementById("name").value;
    let age = parseInt(document.getElementById("age").value);
    let citizenship = document.getElementById("citizenship").value;
    let result = document.getElementById("result");

    if (age >= 18 && citizenship === "Indian") {
        result.style.color = "green";
        result.innerHTML = `✅ ${name}, you are eligible to vote.`;
    } else {
        result.style.color = "red";
        result.innerHTML = `❌ ${name}, you are NOT eligible to vote.`;
    }
});
