import {
  CategoryScale,
  Chart as ChartJS,
  Legend,
  LineElement,
  LinearScale,
  PointElement,
  Tooltip,
} from "chart.js";
import { Line } from "react-chartjs-2";

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, Tooltip, Legend);

export default function ForecastChart({ data }) {
  return (
    <Line
      data={{
        labels: data.map((d) => d.ds),
        datasets: [
          {
            label: "Predicted Cases",
            data: data.map((d) => d.yhat),
            borderColor: "#2563eb",
            tension: 0.3,
          },
        ],
      }}
      options={{
        responsive: true,
        plugins: { legend: { position: "top" } },
      }}
    />
  );
}
