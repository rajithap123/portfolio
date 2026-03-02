function toggleChat() {
  const win = document.getElementById("chat-window");
  win.classList.toggle("open");
}

async function sendMessage() {
  const input = document.getElementById("chat-input");
  const message = input.value.trim();
  if (!message) return;

  appendMessage(message, "user");
  input.value = "";

  const typing = appendMessage("...", "bot");

  try {
    const res = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });
    const data = await res.json();
    typing.textContent = data.reply || "Sorry, something went wrong.";
  } catch {
    typing.textContent = "Error connecting to server.";
  }
}

function appendMessage(text, role) {
  const messages = document.getElementById("chat-messages");
  const div = document.createElement("div");
  div.classList.add("msg", role);
  div.textContent = text;
  messages.appendChild(div);
  messages.scrollTop = messages.scrollHeight;
  return div;
}
