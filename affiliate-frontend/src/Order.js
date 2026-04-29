import React, { useState } from "react";

function Order() {
  const [productId, setProductId] = useState("");
  const [affiliateId, setAffiliateId] = useState("");

  const createOrder = async () => {
    try {
      const res = await fetch("http://127.0.0.1:8000/api/order/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          product_id: productId,
          affiliate_id: affiliateId || null,
        }),
      });

      const data = await res.json();
      alert("✅ Order Created: " + JSON.stringify(data));
    } catch (err) {
      alert("Error creating order");
    }
  };

  return (
    <div style={{ marginBottom: "20px" }}>
      <h2>🛒 Create Order</h2>

      <input
        placeholder="Product ID"
        onChange={(e) => setProductId(e.target.value)}
      />

      <input
        placeholder="Affiliate ID (optional)"
        onChange={(e) => setAffiliateId(e.target.value)}
      />

      <button onClick={createOrder}>Create Order</button>
    </div>
  );
}

export default Order;