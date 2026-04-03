import axios from "axios";
import { useEffect, useState } from "react";

import ForecastChart from "../components/ForecastChart";
import HotspotTable from "../components/HotspotTable";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://127.0.0.1:8000";

export default function Home() {
  const [country, setCountry] = useState("India");
  const [forecast, setForecast] = useState([]);
  const [hotspots, setHotspots] = useState([]);

  useEffect(() => {
    axios.get(`${API_BASE}/forecast/${country}?days=30`).then((res) => {
      setForecast(res.data.forecast);
    });
  }, [country]);

  useEffect(() => {
    axios.get(`${API_BASE}/hotspots?limit=10`).then((res) => {
      setHotspots(res.data.hotspots);
    });
  }, []);

  return (
    <main className="container">
      <h1>Epidemic Intelligence Dashboard</h1>
      <p>Forecasting + hotspot detection for rapid public-health response.</p>

      <section className="card">
        <label htmlFor="country">Country:</label>
        <select id="country" value={country} onChange={(e) => setCountry(e.target.value)}>
          {["India", "US", "Italy", "Brazil", "South Africa"].map((name) => (
            <option key={name} value={name}>
              {name}
            </option>
          ))}
        </select>
        <ForecastChart data={forecast} />
      </section>

      <section className="card">
        <h2>Top Hotspots</h2>
        <HotspotTable hotspots={hotspots} />
      </section>
    </main>
  );
}
