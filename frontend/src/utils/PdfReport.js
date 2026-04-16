import jsPDF from "jspdf";
import "jspdf-autotable";

export function generatePdfReport({ title, input, output, charts }) {
  const doc = new jsPDF();

  // PAGE 1 – COVER
  doc.setFontSize(18);
  doc.text("CDSCO AI REGULATORY AUTOMATION REPORT", 20, 30);
  doc.setFontSize(12);
  doc.text(title, 20, 45);

  doc.addPage();

  // PAGE 2 – CONTENT SUMMARY
  doc.setFontSize(14);
  doc.text("Executive Summary", 14, 20);
  doc.setFontSize(10);
  doc.text("This report is generated using AI-assisted regulatory workflows.", 14, 30);

  doc.addPage();

  // PAGE 3 – USER INPUT + OUTPUT
  doc.text("Input Provided", 14, 20);
  doc.setFontSize(9);
  doc.text(JSON.stringify(input, null, 2).slice(0, 1000), 14, 30);

  doc.addPage();

  // PAGE 4 – TABLES / CSV DATA
  if (Array.isArray(output)) {
    doc.autoTable({
      startY: 20,
      head: [Object.keys(output[0])],
      body: output.map(row => Object.values(row)),
      styles: { fontSize: 8 },
    });
  }

  doc.addPage();

  // PAGE 5 – CONCLUSION
  doc.setFontSize(14);
  doc.text("Conclusion", 14, 20);
  doc.setFontSize(10);
  doc.text(
    "The above findings support regulatory decision-making by enabling faster review, prioritisation, and audit-ready documentation.",
    14,
    30
  );

  doc.save("CDSCO_Regulatory_Report.pdf");
}