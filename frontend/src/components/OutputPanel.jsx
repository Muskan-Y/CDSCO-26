import jsPDF from "jspdf";
import PaginatedTable from "./PaginatedTable";
import { generatePdfReport } from "../utils/PdfReport";

export default function OutputPanel({ output, feature }) {
  if (!output) return null;

  const downloadCSV = (rows, filename = "cdsco-results.csv") => {
    if (!rows || rows.length === 0) return;

    const header = Object.keys(rows[0]).join(",");
    const body = rows
      .map((row) =>
        Object.values(row)
          .map((value) => {
            const safeValue = String(value ?? "").replace(/"/g, '""');
            return `"${safeValue}"`;
          })
          .join(",")
      )
      .join("\n");

    const csv = `${header}\n${body}`;
    const blob = new Blob([csv], { type: "text/csv;charset=utf-8;" });
    const link = document.createElement("a");
    link.href = URL.createObjectURL(blob);
    link.download = filename;
    link.click();
    URL.revokeObjectURL(link.href);
  };

  // ✅ Convert output to displayable string safely
  let displayText = "";

  if (Array.isArray(output)) {
    // ✅ CSV / batch outputs
    if (output.length > 0 && typeof output[0] === "object") {
      return (
        <div style={{ marginTop: "20px" }}>
          <button
            onClick={() => downloadCSV(output, `${feature || "output"}.csv`)}
            style={{ padding: "8px 14px", marginBottom: "14px", background: "#2563eb", color: "#fff", border: "none", borderRadius: "6px", cursor: "pointer" }}
          >
            Download CSV
          </button>
          <PaginatedTable rows={output} />
        </div>
      );
    }

    // fallback for string arrays
    return (
      <div className="output">
        {output.map((row, i) => (
          <div key={i}>{JSON.stringify(row)}</div>
        ))}
      </div>
    );
  }

  if (typeof output === "string") {
    displayText = output;
  } else {
    displayText = JSON.stringify(output, null, 2);
  }

  const severityColor = (severity) => {
    switch (severity) {
      case "Fatal":
      case "Death":
        return "#dc2626"; // red
      case "Serious":
      case "Hospitalisation":
        return "#f97316"; // orange
      case "Non-serious":
      case "Recovered":
        return "#16a34a"; // green
      default:
        return "#000000";
    }
  };

  if (output && typeof output === "object" && !Array.isArray(output) && output.completeness_score !== undefined) {
    return (
      <>
        <h4>Completeness Score: {output.completeness_score}%</h4>
        <progress value={output.completeness_score} max="100" />
        <p><b>Missing Fields:</b></p>
        <ul>
          {output.missing?.map((m, i) => <li key={i}>{m}</li>)}
        </ul>
      </>
    );
  }

  if (output && typeof output === "object" && !Array.isArray(output)) {
    return (
      <div className="output">
        {Object.entries(output).map(([key, value]) => (
          <div key={key} style={{ marginBottom: "8px" }}>
            <strong>{key}:</strong>{" "}
            <span
              style={{
                color: key === "severity" || key === "outcome"
                  ? severityColor(value)
                  : "inherit",
                fontWeight:
                  key === "severity" || key === "outcome" ? "bold" : "normal",
              }}
            >
              {String(value)}
            </span>
          </div>
        ))}
      </div>
    );
  }

  // ✅ Highlight anonymised tokens ONLY if string
  const highlighted = displayText.replace(
    /TOKEN_[A-Za-z0-9]+/g,
    match => `<span class="token">${match}</span>`
  );

  const exportPDF = () => {
    const doc = new jsPDF();
    doc.text(displayText, 10, 10);
    doc.save("cdsco-output.pdf");
  };

  return (
    <div style={{ marginTop: "25px" }}>

      {/* ✅ Compliance + export */}
      <div style={{
        display: "flex",
        justifyContent: "space-between",
        alignItems: "center",
        marginBottom: "12px"
      }}>
        <div>
          <span className="badge">DPDP Act 2023</span>
          <span className="badge">NDHM</span>
          <span className="badge">ICMR</span>
          <span className="badge">CDSCO</span>
        </div>

        
<button
  onClick={() => generatePdfReport({
    title: feature,
    input: "User provided input",
    output,
  })}
>
  Download PDF Report
</button>

{/* 
        // {/* <button
        //   onClick={exportPDF}
        //   style={{
        //     padding: "6px 14px",
        //     background: "#2563eb",
        //     color: "#fff",
        //     border: "none",
        //     borderRadius: "6px",
        //     cursor: "pointer",
        //     fontSize: "13px"
        //   }}
        // >
        //   Export as PDF
        // </button> */}

      </div>

      {/* ✅ Output */}
      <div
        className="output"
        dangerouslySetInnerHTML={{ __html: highlighted }}
      />
    </div>
  );
}