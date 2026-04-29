import React, { useState } from "react";
import { Bar } from "react-chartjs-2";
import {
  Chart as ChartJS,
  BarElement,
  CategoryScale,
  LinearScale,
  Tooltip,
  Legend,
} from "chart.js";

ChartJS.register(BarElement, CategoryScale, LinearScale, Tooltip, Legend);

function Dashboard() {
  const [data, setData] = useState(null);

  const loadDashboard = async () => {
    try {
      const res = await fetch("http://127.0.0.1:8000/api/dashboard/");
      const json = await res.json();
      setData(json);
    } catch (err) {
      alert("Error fetching dashboard");
    }
  };

  const chartData = {
    labels: ["Revenue", "Total Commission", "Pending", "Paid"],
    datasets: [
      {
        label: "Affiliate Stats",
        data: data
          ? [
              data.total_revenue,
              data.total_commission,
              data.pending_commission,
              data.paid_commission,
            ]
          : [],
        backgroundColor: ["blue", "green", "orange", "purple"],
      },
    ],
  };

  return (
    <div>
      <h2>📊 Dashboard</h2>

      <button onClick={loadDashboard}>Load Dashboard</button>

      {data && (
        <>
          <div style={{ display: "flex", gap: "20px", marginTop: "10px" }}>
            <div className="card">🛒 Orders: {data.total_orders}</div>
            <div className="card">💰 ₹{data.total_revenue}</div>
            <div className="card">🎯 ₹{data.total_commission}</div>
          </div>

          {/* 🔥 CHART */}
          <div style={{ marginTop: "30px" }}>
            <Bar data={chartData} />
          </div>
        </>
      )}
    </div>
  );
}

export default Dashboard;