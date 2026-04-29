import React from "react";
import Dashboard from "./Dashboard";
import Order from "./Order";
import Visit from "./Visit";
import "./App.css";

function App() {
  return (
    <div className="container">
      <h1>🚀 Affiliate System</h1>

      <div className="card">
        <Dashboard />
      </div>

      <div className="card">
        <Visit />
      </div>

      <div className="card">
        <Order />
      </div>
    </div>
  );
}

export default App;