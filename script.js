let data = [];
let streak = 0;
let currentCat = null;
let gameFrozen = false;

async function loadData() {
    const res = await fetch("data.json");
    data = await res.json();
    newRound();
}

function shuffle(arr) {
    return arr.sort(() => Math.random() - 0.5);
}

function newRound() {
    if (gameFrozen) return;

    currentCat = data[Math.floor(Math.random() * data.length)];

    document.getElementById("cat-image").src = "game-assets/" + currentCat.src;

    const allBreeds = [...new Set(data.map(d => d.breed))];
    const wrong = allBreeds.filter(b => b !== currentCat.breed);
    const wrong3 = shuffle(wrong).slice(0, 3);

    const options = shuffle([currentCat.breed, ...wrong3]);

    options.forEach((breed, i) => {
        const btn = document.getElementById("option" + i);
        btn.textContent = breed;
        btn.className = "option-btn";
        btn.disabled = false;
        btn.onclick = () => checkAnswer(breed, btn);
    });

    document.getElementById("result").textContent = "";
}

function checkAnswer(selectedBreed, buttonElement) {
    if (gameFrozen) return;

    const buttons = document.querySelectorAll(".option-btn");
    buttons.forEach(b => b.classList.add("disabled"));

    if (selectedBreed === currentCat.breed) {
        streak++;
        buttonElement.classList.add("correct");
        document.getElementById("result").textContent = "Correct!";
        document.getElementById("streak").textContent = "Streak: " + streak;

        setTimeout(newRound, 1200);
    } 
    else {
        buttonElement.classList.add("wrong");
        document.getElementById("result").textContent = "Wrong!";

        // lock game
        gameFrozen = true;

        // show overlay message
        const msg = `❌ Wrong! The correct answer was: <br><b>${currentCat.breed}</b><br><br>Your streak: <b>${streak}</b>`;
        document.getElementById("overlay-msg").innerHTML = msg;

        document.getElementById("overlay").style.display = "flex";

        // reset streak for next game
        streak = 0;
    }
}

// PLAY AGAIN BUTTON
document.getElementById("play-again-btn").onclick = function () {
    document.getElementById("overlay").style.display = "none";
    gameFrozen = false;
    document.getElementById("streak").textContent = "Streak: 0";
    newRound();
};

window.onload = loadData;
