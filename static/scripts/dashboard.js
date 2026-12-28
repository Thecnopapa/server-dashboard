


async function pingAll(button) {
    console.log("Pinging all servers");
    button.classList.remove("ping-failed");
    button.classList.add("pinging");
    fetch("/dashboard/refresh/all", {method:"POST"}).then(resp => {
        button.classList.remove("pinging");
        if (resp.ok) {
            button.classList.add("pinged");

            setTimeout(() => {button.classList.remove("pinged"); location.reload()}, 2000);
        } else {
            button.classList.add("ping-failed");
        }
    });


}

async function pingServer(address, port, button) {
    button.classList.remove("ping-failed");
    button.classList.add("pinging");
    let card = button.parentElement;
    console.log("Pinging:", address, port);
    fetch("/dashboard/refresh/"+String(port), {method:"POST"}).then(async resp => {
        await resp
        button.classList.remove("pinging");
        if (resp.ok) {
            button.classList.add("pinged");
            let data = await resp.json()
            // .then(d => {
            //     console.log(d);
            //     return d
            // })
            console.log({data});
            console.log(data.status);
            let timestamp = Number(data.timestamp);
            card.querySelector(".last-refresh").setAttribute("timestamp", timestamp);
            calculateDelta(card.querySelector(".last-refresh"));

            if (data.status === "online") {
                console.log("Server is online")
                card.classList.add("online")
                card.classList.remove("offline")
                card.querySelector(".server-status").innerText = data.status;
                card.querySelector(".ping").innerText = data.ms;
                if (data.max_players){card.querySelector(".player-max").innerText = data.max_players}
                if (data.num_players){card.querySelector(".player-count").innerText = data.num_players}
                if (data.motd){card.querySelector(".server-name").innerText = data.motd}


               
            } else {
                console.log("Server is offline")
                card.classList.remove("online")
                card.classList.add("offline")
            }





            setTimeout(() => {button.classList.remove("pinged")}, 2000);
        } else {
            button.classList.add("ping-failed");
        }


    });

}



function calculateDelta (element) {
    let timestamp = Number(element.getAttribute("timestamp"));
    if (timestamp === undefined || timestamp === null || timestamp === ""){
        return
    }
    let date = new Date()
    let now = Math.floor(date.getTime()/1000) + date.getTimezoneOffset() * 60;
    let seconds = now - timestamp;
    // console.log({now, timestamp});
    let text2 = element.nextElementSibling;
    if (seconds === 0){
        element.innerText = "Just now";
        text2.classList.add("hidden");

    } else {
        let days = Math.floor(seconds / 86400);
        seconds = seconds - (86400*days);
        let hours = Math.floor(seconds / 3600);
        seconds = seconds - (3600*hours);
        let minutes = Math.floor(seconds / 60);
        seconds = seconds - (60*minutes);
        let timedelta = Temporal.Duration.from({days:days, hours:hours, minutes:minutes, seconds:seconds});
        // console.log(timedelta);
        // console.log(timedelta.toLocaleString());
        element.innerText = timedelta.toLocaleString();
        text2.classList.remove("hidden")
    }

}


function copyAddress(button) {
    navigator.clipboard.writeText(button.innerText);
    alert("Copied the Address: " + button.innerText);
}



function refreshTimestamps(){
    document.documentElement.querySelector(".server-grid").querySelectorAll(".last-refresh").forEach(el => {
        calculateDelta(el)
    });
}


window.addEventListener("load", refreshTimestamps)
setInterval(refreshTimestamps, 5000)
