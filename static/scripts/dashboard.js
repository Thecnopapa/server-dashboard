


async function pingAll() {
    console.log("Pinging all servers")
    fetch("/dashboard/refresh/all")
}

async function pingServer(address, port) {
    let button = event.target;
    let card = button.parentElement;
    console.log("Pinging:", address, port)
}
