import { useState, useEffect } from "react";
import axios from "axios";

interface ModerationResult {
  message: string;
  is_clean: boolean;
  labels: string[];
  probabilities: Record<string, number>;
  action: "block" | "review" | "warn" | "allow";
  flagged_by_rule: boolean;
}

interface Props {
  message: string;
}

export default function MessageModerator({
  message,
}: Props) {
  const [result, setResult] =
    useState<ModerationResult | null>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (!message.trim()) {
      setResult(null);
      return;
    }

    const timer = setTimeout(async () => {
      setLoading(true);
      try {
        const res = await axios.post(
          "http://127.0.0.1:8000/predict",
          { message }
        );
        setResult(res.data);
      } catch (err) {
        console.error(err);
      }
      setLoading(false);
    }, 500);

    return () => clearTimeout(timer);
  }, [message]);

  if (!message)
    return (
      <p className="text-gray-500">Nhập tin nhắn...</p>
    );
  if (loading) return <p>Đang kiểm tra... 🔍</p>;
  if (!result) return null;

  const { action, labels, flagged_by_rule } = result;

  if (action === "block") {
    return (
      <div className="p-4 bg-red-100 border border-red-400 rounded">
        <p className="text-red-800 font-bold">
          Tin nhắn vi phạm nội quy
        </p>
        {flagged_by_rule && (
          <small>(Bị chặn bởi quy tắc)</small>
        )}
        <button className="mt-2 text-sm underline">
          Gửi khiếu nại
        </button>
      </div>
    );
  }

  if (action === "review") {
    return (
      <div className="blur-sm p-4 bg-gray-200 rounded relative">
        <span className="absolute top-2 right-2 bg-yellow-500 text-white px-2 py-1 text-xs rounded">
          Đang chờ duyệt
        </span>
        <p>{message}</p>
      </div>
    );
  }

  if (action === "warn") {
    return (
      <div className="bg-yellow-50 border border-yellow-300 p-4 rounded relative group">
        <p>{message}</p>
        <div className="invisible group-hover:visible absolute bg-black text-white text-xs p-2 rounded">
          Cảnh báo: nội dung nhạy cảm ({labels.join(", ")})
        </div>
      </div>
    );
  }

  return <p>{message}</p>;
}
