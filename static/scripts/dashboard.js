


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
    fetch("/dashboard/refresh/"+String(port), {method:"POST"}).then(resp => {
        button.classList.remove("pinging");
        if (resp.ok) {
            button.classList.add("pinged");
            console.log(resp.json());
            setTimeout(() => {button.classList.remove("pinged")}, 2000);
        } else {
            button.classList.add("ping-failed");
        }


    });

}


function copyAddress(button) {
    navigator.clipboard.writeText(button.innerText);
    alert("Copied the Address: " + button.innerText);
}