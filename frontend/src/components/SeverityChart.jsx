export default function SeverityChart({ cases }) {
  if (!cases || cases.length === 0) return null;

  const counts = { Fatal: 0, Serious: 0, "Non-serious": 0 };

  cases.forEach(c => {
    if (counts[c.severity] !== undefined) {
      counts[c.severity]++;
    }
  });

  const badgeClass = (severity) => {
    if (severity === "Fatal") return "severity-badge severity-fatal";
    if (severity === "Serious") return "severity-badge severity-serious";
    return "severity-badge severity-non-serious";
  };

  return (
    <div style={{ marginTop: "20px" }}>
      <h4>SAE Severity Distribution</h4>

      {Object.entries(counts).map(([key, val]) => (
        <div key={key} style={{ marginBottom: "8px" }}>
          <span>{key}</span>
          <span className={badgeClass(key)}>{val}</span>
        </div>
      ))}
    </div>
  );
}