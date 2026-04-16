import jsPDF from "jspdf";

function drawKeyValueTable(doc, rows, startY) {
  const labelX = 14;
  const valueX = 90;
  let y = startY;

  doc.setFontSize(12);
  rows.forEach(([label, value]) => {
    doc.text(`${label}:`, labelX, y);
    doc.text(String(value), valueX, y);
    y += 10;
  });
}

function drawCases(doc, cases) {
  let y = 30;
  const pageHeight = 280;

  doc.setFontSize(11);
  doc.text("Stage 2 Case Results", 14, 20);

  cases.slice(0, 8).forEach((c, idx) => {
    if (y > pageHeight) {
      doc.addPage();
      y = 30;
    }

    const caseText = c.case_text || c.application_type || c.event_summary || "-";
    const ruleText = c.rule_severity || c.completion_percentage || c.outcome || "-";
    const mlText = c.ml_severity || c.severity || c.status || "-";

    doc.setFont("helvetica", "bold");
    doc.text(`Case ${idx + 1}`, 14, y);
    doc.setFont("helvetica", "normal");
    y += 8;
    doc.text(`Text: ${caseText}`, 16, y, { maxWidth: 180 });
    y += 8;
    doc.text(`Rule / Completeness: ${ruleText}`, 16, y, { maxWidth: 180 });
    y += 8;
    doc.text(`ML / Outcome: ${mlText}`, 16, y, { maxWidth: 180 });
    y += 12;
  });
}

export function generateStage2PDF(stage2Data, cases = []) {
  const doc = new jsPDF();
  const feature = stage2Data.feature || "Stage 2 Live";
  const source = stage2Data.fileName || stage2Data.inputSource || "Text paste";

  doc.setFont("helvetica", "bold");
  doc.setFontSize(22);
  doc.text("CDSCO Regulatory Intelligence", 14, 28);
  doc.setFontSize(12);
  doc.setFont("helvetica", "normal");
  doc.text(`Feature: ${feature}`, 14, 38);
  doc.text(`Input source: ${source}`, 14, 46);
  doc.text("Generated stage 2 live metrics report.", 14, 64);

  doc.addPage();
  doc.setFontSize(16);
  doc.setFont("helvetica", "bold");
  doc.text("Stage 2 Live Model Metrics", 14, 20);
  doc.setFont("helvetica", "normal");

  const live = stage2Data.stage2_live || {};
  const metricRows = [
    ["Decision", live.decision || "N/A"],
    ["Confidence", `${Math.round((live.confidence ?? 0) * 100)}%`],
    ["Latency", `${live.latency_ms ?? 0} ms`],
  ];

  drawKeyValueTable(doc, metricRows, 30);

  const barData = live.chart_data?.bar || [];
  if (barData.length > 0) {
    doc.addPage();
    doc.setFontSize(16);
    doc.setFont("helvetica", "bold");
    doc.text("Stage 2 Bar Chart", 14, 20);
    doc.setFont("helvetica", "normal");

    const chartStartY = 34;
    const chartWidth = 160;
    const maxValue = Math.max(...barData.map((row) => row.value), 1);

    barData.forEach((row, idx) => {
      const y = chartStartY + idx * 20;
      const width = (row.value / maxValue) * chartWidth;
      doc.setFillColor(37, 99, 235);
      doc.rect(14, y, width, 10, "F");
      doc.setTextColor(15, 23, 42);
      doc.text(`${row.label}: ${row.value}%`, 14, y + 8);
    });

    doc.setTextColor(0, 0, 0);
  }

  if (cases.length > 0) {
    doc.addPage();
    drawCases(doc, cases);
  }

  doc.addPage();
  doc.setFontSize(14);
  doc.setFont("helvetica", "bold");
  doc.text("Notes", 14, 20);
  doc.setFont("helvetica", "normal");
  doc.setFontSize(11);
  doc.text(
    "This report contains the input source, stage 2 decision metrics, and a bar chart summary.",
    14,
    30,
    { maxWidth: 180 }
  );

  const safeName = `CDSCO_Stage2_Report_${feature.replace(/\s+/g, "_")}.pdf`;
  doc.save(safeName);
}
