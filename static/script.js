const table = document.getElementById("rooms");

const allButton = document.getElementById("allButton");
const horrorButton = document.getElementById("horrorButton");
const addButton = document.getElementById("addButton");
const updateButton = document.getElementById("updateButton");
const deleteButton = document.getElementById("deleteButton");

const title = document.getElementById("title");
const message = document.getElementById("message");

const roomId = document.getElementById("roomId");
const roomName = document.getElementById("roomName");
const roomGenre = document.getElementById("roomGenre");
const roomHorror = document.getElementById("roomHorror");
const roomLiveActor = document.getElementById("roomLiveActor");


function loadRooms(url) {
    fetch(url)
        .then(response => response.json())
        .then(rooms => {
            table.innerHTML = "";

            for (const room of rooms) {
                const row = document.createElement("tr");

                row.innerHTML = `
                    <td>${room.id}</td>
                    <td>${room.name}</td>
                    <td>${room.genre}</td>
                    <td>${room.horror}</td>
                    <td>${room.live_actor}</td>
                `;

                table.appendChild(row);
            }
        });
}


function getRoomData() {
    return {
        name: roomName.value,
        genre: roomGenre.value,
        horror: Number(roomHorror.value),
        live_actor: Number(roomLiveActor.value)
    };
}


function addRoom() {
    const data = getRoomData();

    fetch("/api/rooms", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    })
        .then(response => response.json())
        .then(data => {
            message.innerText = data.message;
            loadRooms("/api/rooms");
        });
}


function updateRoom() {
    const id = roomId.value;
    const data = getRoomData();

    fetch("/api/rooms/" + id, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    })
        .then(response => response.json())
        .then(data => {
            message.innerText = data.message;
            loadRooms("/api/rooms");
        });
}


function deleteRoom() {
    const id = roomId.value;

    fetch("/api/rooms/" + id, {
        method: "DELETE"
    })
        .then(response => response.json())
        .then(data => {
            message.innerText = data.message;
            loadRooms("/api/rooms");
        });
}


allButton.addEventListener("click", function () {
    title.innerText = "Alle Escape Rooms";
    loadRooms("/api/rooms");
});


horrorButton.addEventListener("click", function () {
    title.innerText = "Horror Escape Rooms";
    loadRooms("/api/rooms/horror");
});


addButton.addEventListener("click", function () {
    addRoom();
});


updateButton.addEventListener("click", function () {
    updateRoom();
});


deleteButton.addEventListener("click", function () {
    deleteRoom();
});


loadRooms("/api/rooms");
