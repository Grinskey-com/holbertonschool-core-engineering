const WS_URL = "ws://localhost:8000/ws";

const statusEl = document.getElementById("status");
const messagesEl = document.getElementById("messages");
const usernameEl = document.getElementById("username");
const messageEl = document.getElementById("message");
const sendBtn = document.getElementById("send");

let socket;

function timestamp() {
  return new Date().toLocaleTimeString();
}

function addMessage(kind, author, text) {
  const li = document.createElement("li");
  li.className = `msg ${kind}`;

  if (kind !== "system") {
    const meta = document.createElement("span");
    meta.className = "meta";
    meta.textContent = `${author} · ${timestamp()}`;
    li.appendChild(meta);
  }

  const body = document.createElement("span");
  body.textContent = text; // textContent avoids HTML injection
  li.appendChild(body);

  messagesEl.appendChild(li);
  messagesEl.scrollTop = messagesEl.scrollHeight;
}

function setStatus(online) {
  statusEl.textContent = online ? "Connected" : "Disconnected";
  statusEl.className = `status ${online ? "online" : "offline"}`;
  sendBtn.disabled = !online;
}

function connect() {
  socket = new WebSocket(WS_URL);

  socket.onopen = () => {
    setStatus(true);
    addMessage("system", "", "Connection established.");
  };

  socket.onmessage = (event) => {
    addMessage("received", "Server", event.data);
  };

  socket.onclose = () => {
    setStatus(false);
    addMessage("system", "", "Connection lost. Retrying in 3 seconds...");
    setTimeout(connect, 3000);
  };

  socket.onerror = () => socket.close();
}

function sendMessage() {
  const text = messageEl.value.trim();
  if (!text || socket.readyState !== WebSocket.OPEN) return;

  const name = usernameEl.value.trim() || "Guest";
  socket.send(text);
  addMessage("sent", name, text);
  messageEl.value = "";
  messageEl.focus();
}

sendBtn.addEventListener("click", sendMessage);
messageEl.addEventListener("keydown", (e) => {
  if (e.key === "Enter") sendMessage();
});

connect();
