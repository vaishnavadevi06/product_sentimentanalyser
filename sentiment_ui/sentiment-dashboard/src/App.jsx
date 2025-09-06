import React, { useState } from "react";
import axios from "axios";
import {
  PieChart,
  Pie,
  Cell,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from "recharts";
const COLORS = ["#4CAF50", "#F44336", "#FFC107"]; 
function App() {
  const [product, setProduct] = useState("");
  const [reviews, setReviews] = useState([]);
  const [sentimentData, setSentimentData] = useState([]);
  const fetchReviews = async () => {
    if (!product) return alert("Enter a product name!");
    try {
      const res = await axios.get("http://127.0.0.1:5000/api/reviews", 
 
 {
        params: { product, source: "both" },
      });
      setReviews(res.data);
      const summary = { positive: 0, negative: 0, neutral: 0 };
      res.data.forEach((r) => {
        summary[r.sentiment]++;
      });
    setSentimentData([
        { name: "Positive", value: summary.positive },
        { name: "Negative", value: summary.negative },
        { name: "Neutral", value: summary.neutral },
      ]);
    } catch (err) {
      console.error(err);
      alert("Error fetching reviews. Check if Flask backend is running.");
    }
  };
return (
    <div className="p-6 font-sans">
      <h1 className="text-2xl font-bold mb-4 text-center">
        Product Sentiment Analyzer
      </h1>
  {/* Search bar */}
      <div className="flex justify-center mb-6">
        <input
          type="text"
          placeholder="Enter product name (e.g. iPhone 16)"
          value={product}
          onChange={(e) => setProduct(e.target.value)}
          className="border p-2 rounded w-1/2"
        />
        <button
          onClick={fetchReviews}
          className="ml-2 bg-blue-500 text-white px-4 py-2 rounded"
        >
          Analyze
        </button>
      </div>
      {/* Chart */}
      {sentimentData.length > 0 && (
        <div className="w-full flex justify-center mb-6">
          <ResponsiveContainer width="50%" height={300}>
            <PieChart>
              <Pie
                data={sentimentData}
                cx="50%"
                cy="50%"
                labelLine={false}
                outerRadius={120}
                fill="#8884d8"
                dataKey="value"
                label
              >
                {sentimentData.map((entry, index) => (
                  <Cell key={index} fill={COLORS[index % COLORS.length]} />
                ))}
              </Pie>
              <Tooltip />
              <Legend />
            </PieChart>
          </ResponsiveContainer>
        </div>
      )}
    {/* Reviews */}
      {reviews.length > 0 && (
        <div>
          <h2 className="text-xl font-semibold mb-3">Reviews</h2>
          <ul className="space-y-3">
            {reviews.map((r, i) => (
              <li
                key={i}
                className="border p-3 rounded shadow-sm flex justify-between"
              >
                <span>
                  <strong>{r.source}:</strong> {r.review}
                </span>
                <span
                  className={`px-2 py-1 rounded text-white ${
                    r.sentiment === "positive"
                      ? "bg-green-500"
                      : r.sentiment === "negative"
                      ? "bg-red-500"
                      : "bg-yellow-500"
                  }`}
                >
                  {r.sentiment}
                </span>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}
export default App;