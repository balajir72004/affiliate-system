import React, { useState } from "react";

function Visit() {
  const [productId, setProductId] = useState("");
  const [affiliateId, setAffiliateId] = useState("");

  const visitProduct = async () => {
    try {
      const res = await fetch(
        `http://127.0.0.1:8000/api/visit/${productId}/?ref=${affiliateId}`
      );
      const data = await res.json();
      alert("✅ Visit tracked: " + JSON.stringify(data));
    } catch (err) {
      alert("Error tracking visit");
    }
  };

  return (
    <div style={{ marginBottom: "20px" }}>
      <h2>🔗 Visit Product</h2>

      <input
        placeholder="Product ID"
        onChange={(e) => setProductId(e.target.value)}
      />

      <input
        placeholder="Affiliate ID"
        onChange={(e) => setAffiliateId(e.target.value)}
      />

      <button onClick={visitProduct}>Visit</button>
    </div>
  );
}

export default Visit;