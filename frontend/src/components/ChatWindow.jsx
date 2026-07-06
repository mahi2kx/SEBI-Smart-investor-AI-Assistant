import React, { useEffect, useRef, useState } from "react";
import { sendChat, getChatHistory } from "../api/client";

const AGENTS = [
  { value: "orchestrator", label: "Auto-route" },
  { value: "portfolio", label: "Portfolio" },
  { value: "compliance", label: "SEBI Compliance" },
  { value: "market", label: "Market Education" },
];

export default function ChatWindow() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [agent, setAgent] = useState("orchestrator");
  const [loading, setLoading] = useState(false);
  const bottomRef = useRef(null);

  useEffect(() => {
    getChatHistory()
      .then((res) =>
        setMessages(res.data.map((m) => ({ role: m.role, content: m.content, agent: m.agent })))
      )
      .catch(() => {});
  }, []);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const handleSend = async (e) => {
    e.preventDefault();
    if (!input.trim()) return;

    const userMsg = { role: "user", content: input, agent };
    setMessages((prev) => [...prev, userMsg]);
    setInput("");
    setLoading(true);

    try {
      const res = await sendChat(userMsg.content, agent);
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: res.data.reply, agent: res.data.agent },
      ]);
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: "Something went wrong. Please try again.", agent },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="chat-window">
      <div className="chat-header">
        <label>
          Agent:
          <select value={agent} onChange={(e) => setAgent(e.target.value)}>
            {AGENTS.map((a) => (
              <option key={a.value} value={a.value}>
                {a.label}
              </option>
            ))}
          </select>
        </label>
      </div>

      <div className="chat-messages">
        {messages.map((m, idx) => (
          <div key={idx} className={`chat-bubble ${m.role}`}>
            <span className="agent-tag">{m.agent}</span>
            <p>{m.content}</p>
          </div>
        ))}
        {loading && <div className="chat-bubble assistant"><p>Thinking…</p></div>}
        <div ref={bottomRef} />
      </div>

      <form className="chat-input" onSubmit={handleSend}>
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask about your portfolio, SEBI rules, or market basics…"
        />
        <button type="submit" disabled={loading}>Send</button>
      </form>
    </div>
  );
}
