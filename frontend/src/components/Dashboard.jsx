import SeverityChart from "./SeverityChart";

export default function Dashboard({ data, cases }) {
  if (!data) return null;

  return (
    <div style={{ marginBottom: "30px" }}>
      {/* ===== KPI CARDS ===== */}
      <div style={{ display: "flex", gap: "20px", marginBottom: "20px" }}>
        <div className="card">
          <h4>Total Records</h4>
          <h2>{data.total}</h2>
        </div>

        <div className="card">
          <h4>High Priority Cases</h4>
          <h2>{data.highPriority}</h2>
        </div>

        <div className="card">
          <h4>Avg Completeness</h4>
          <h2>{data.avgCompleteness}%</h2>
        </div>
      </div>

      {/* <SeverityChart cases={cases} /> */}
    </div>
  );
}