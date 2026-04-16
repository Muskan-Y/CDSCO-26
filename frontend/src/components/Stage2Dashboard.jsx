import { generateStage2PDF } from "../utils/Stage2PdfReport";

export default function Stage2Dashboard({ data, cases = [] }) {
  if (!data || !data.stage2_live) return null;

  const live = data.stage2_live;
  const barData = live.chart_data?.bar || [];
  const inputSource = data.fileName || data.inputSource || "Text input";
  const showDecisionCard = data.feature !== "sugam";

  return (
    <div className="stage2-panel">
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", gap: "16px" }}>
        <div>
          <h3>Stage‑2 Live Intelligence</h3>
          <p style={{ margin: 0, color: "#475569" }}><strong>Feature:</strong> {data.feature || "Live"}</p>
          <p style={{ margin: "4px 0 0", color: "#475569" }}><strong>Input:</strong> {inputSource}</p>
        </div>
        <button
          onClick={() => generateStage2PDF(data, cases)}
          style={{ padding: "10px 18px", background: "#2563eb", color: "#fff", border: "none", borderRadius: "8px", cursor: "pointer" }}
        >
          Download Stage‑2 PDF
        </button>
      </div>

      <div style={{ display: "grid", gridTemplateColumns: showDecisionCard ? "repeat(3, minmax(120px, 1fr))" : "repeat(2, minmax(120px, 1fr))", gap: "14px", marginTop: "20px" }}>
        {showDecisionCard && (
          <div className="card">
            <h4>Decision</h4>
            <div>{live.decision}</div>
          </div>
        )}
        <div className="card">
          <h4>Confidence</h4>
          <div>{Math.round((live.confidence ?? 0) * 100)}%</div>
        </div>
        <div className="card">
          <h4>Latency</h4>
          <div>{live.latency_ms} ms</div>
        </div>
      </div>

      <div style={{ marginTop: "20px" }}>
        <h4>Performance bar chart</h4>
        <div style={{ display: "grid", gap: "12px" }}>
          {barData.map((item) => (
            <div key={item.label} style={{ display: "flex", alignItems: "center", gap: "10px" }}>
              <div style={{ width: "110px", color: "#334155" }}>{item.label}</div>
              <div style={{ flex: 1, height: "14px", background: "#e2e8f0", borderRadius: "999px", overflow: "hidden" }}>
                <div style={{ width: `${Math.min(item.value, 100)}%`, height: "100%", background: "#2563eb" }} />
              </div>
              <div style={{ width: "42px", textAlign: "right", color: "#0f172a" }}>{item.value}%</div>
            </div>
          ))}
        </div>
      </div>

      {data.duplicates?.duplicate_count > 0 && (
        <div style={{ marginTop: "18px", padding: "14px", background: "#eff6ff", borderRadius: "8px" }}>
          <strong>Duplicate SAE Narratives:</strong> {data.duplicates.duplicate_count} pairs found.
        </div>
      )}
    </div>
  );
}