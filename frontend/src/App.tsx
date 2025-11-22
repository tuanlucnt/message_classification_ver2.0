import { useState } from "react";
import MessageModerator from "./components/MessageModerator";

function App() {
  const [msg, setMsg] = useState("");

  return (
    <div className="max-w-2xl mx-auto p-8">
      <h1 className="text-3xl font-bold mb-6">
        Vietnamese Content Moderator
      </h1>
      <textarea
        value={msg}
        onChange={(e) => setMsg(e.target.value)}
        className="w-full p-4 border rounded-lg"
        rows={4}
        placeholder="Nhập tin nhắn để kiểm tra..."
      />
      <div className="mt-6">
        <MessageModerator message={msg} />
      </div>
    </div>
  );
}

export default App;
