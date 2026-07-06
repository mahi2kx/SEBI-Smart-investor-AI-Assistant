import React, { useEffect, useState } from "react";
import { getHoldings, addHolding, deleteHolding, getMe } from "../api/client";
import ChatWindow from "../components/ChatWindow";

export default function Dashboard() {
  const [user, setUser] = useState(null);
  const [holdings, setHoldings] = useState([]);
  const [form, setForm] = useState({
    symbol: "",
    quantity: "",
    avg_buy_price: "",
    asset_class: "equity",
  });

  const loadData = () => {
    getMe().then((res) => setUser(res.data)).catch(() => {});
    getHoldings().then((res) => setHoldings(res.data)).catch(() => {});
  };

  useEffect(() => {
    loadData();
  }, []);

  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const handleAdd = async (e) => {
    e.preventDefault();
    await addHolding({
      ...form,
      quantity: parseFloat(form.quantity),
      avg_buy_price: parseFloat(form.avg_buy_price),
    });
    setForm({ symbol: "", quantity: "", avg_buy_price: "", asset_class: "equity" });
    loadData();
  };

  const handleDelete = async (id) => {
    await deleteHolding(id);
    loadData();
  };

  return (
    <div className="dashboard">
      <div className="dashboard-left">
        <h2>Welcome{user ? `, ${user.full_name}` : ""}</h2>
        <p className="risk-tag">Risk profile: {user?.risk_profile}</p>

        <h3>Your Holdings</h3>
        <table className="holdings-table">
          <thead>
            <tr>
              <th>Symbol</th><th>Qty</th><th>Avg Price</th><th>Class</th><th></th>
            </tr>
          </thead>
          <tbody>
            {holdings.map((h) => (
              <tr key={h.id}>
                <td>{h.symbol}</td>
                <td>{h.quantity}</td>
                <td>{h.avg_buy_price}</td>
                <td>{h.asset_class}</td>
                <td><button onClick={() => handleDelete(h.id)}>✕</button></td>
              </tr>
            ))}
          </tbody>
        </table>

        <form className="holding-form" onSubmit={handleAdd}>
          <input name="symbol" placeholder="Symbol (e.g. RELIANCE)" value={form.symbol} onChange={handleChange} required />
          <input name="quantity" placeholder="Quantity" type="number" step="any" value={form.quantity} onChange={handleChange} required />
          <input name="avg_buy_price" placeholder="Avg Buy Price" type="number" step="any" value={form.avg_buy_price} onChange={handleChange} required />
          <select name="asset_class" value={form.asset_class} onChange={handleChange}>
            <option value="equity">Equity</option>
            <option value="mutual_fund">Mutual Fund</option>
            <option value="bond">Bond</option>
            <option value="etf">ETF</option>
          </select>
          <button type="submit">Add Holding</button>
        </form>
      </div>

      <div className="dashboard-right">
        <ChatWindow />
      </div>
    </div>
  );
}
