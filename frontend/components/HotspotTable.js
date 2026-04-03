export default function HotspotTable({ hotspots }) {
  return (
    <table className="table">
      <thead>
        <tr>
          <th>Country</th>
          <th>Risk Score</th>
          <th>Growth Rate</th>
          <th>Cluster</th>
        </tr>
      </thead>
      <tbody>
        {hotspots.map((row) => (
          <tr key={row.country}>
            <td>{row.country}</td>
            <td>{row.risk_score.toFixed(4)}</td>
            <td>{(row.growth_rate * 100).toFixed(2)}%</td>
            <td>{row.cluster}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
