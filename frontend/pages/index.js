import { Line } from "react-chartjs-2";
import axios from "axios";
import { useEffect, useState } from "react";

export default function Home() {
  const [data, setData] = useState([]);

  useEffect(() => {
    axios.get("http://127.0.0.1:8000/forecast")
      .then((res) => setData(res.data));
  }, []);

  const chartData = {
    labels: data.map((d) => d.ds),
    datasets: [
      {
        label: "Predicted Cases",
        data: data.map((d) => d.yhat),
        borderWidth: 2,
      },
    ],
  };

  return (
    <div style={{ padding: 40 }}>
      <h1>Epidemic Forecast Dashboard</h1>
      <Line data={chartData} />
    </div>
  );
}
