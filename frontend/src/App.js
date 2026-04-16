import { useState, useEffect } from "react";
import "./App.css";

import FeatureCard from "./components/FeatureCard";
import InputPanel from "./components/InputPanel";
import OutputPanel from "./components/OutputPanel";
import Dashboard from "./components/Dashboard";
import CsvCompare from "./components/CsvCompare";
import Stage2Dashboard from "./components/Stage2Dashboard";

import { getStage2Evaluation } from "./services/api";

function App() {
  const [feature, setFeature] = useState("anonymise");
  const [output, setOutput] = useState(null);
  const [stage2Data, setStage2Data] = useState(null);

  // ✅ LOAD STAGE‑2 DATA SAFELY
  useEffect(() => {
    getStage2Evaluation()
      .then(setStage2Data)
      .catch(() => setStage2Data(null));
  }, []);

  // ✅ STAGE‑1 DASHBOARD DATA
  const dashboardData = (() => {
    if (!output) return null;

    if (Array.isArray(output)) {
      const highPriority = output.filter(r => r.sae_outcome === "Death").length;
      const completenessRows = output.filter(
        (r) => r.completion_percentage !== undefined || r.completeness_score !== undefined
      );
      const avgCompleteness = completenessRows.length
        ? Math.round(
            completenessRows.reduce(
              (sum, row) =>
                sum +
                (row.completion_percentage ?? row.completeness_score ?? 0),
              0
            ) / completenessRows.length
          )
        : 0;

      return {
        total: output.length,
        highPriority,
        avgCompleteness
      };
    }

    if (typeof output === "object") {
      const completionValue =
        output.completion_percentage ??
        output.completeness_score ??
        (output.present_items
          ? Math.round(
              (output.present_items.length * 100) /
                (output.present_items.length + (output.missing_items?.length ?? 0))
            )
          : 0);

      if (feature === "sugam" || feature === "completeness") {
        return {
          total: 1,
          highPriority: 0,
          avgCompleteness: completionValue
        };
      }
    }

    return null;
  })();

  return (
    <div className="app">

      {/* ===== HERO ===== */}
      <div className="hero">
        <h1>CDSCO AI Regulatory Intelligence Platform</h1>
        <p>
          Secure anonymisation & regulatory intelligence for faster,
          consistent approvals
        </p>
      </div>

      {/* ===== FEATURE CARDS ===== */}
      <div className="card-grid">
        <FeatureCard
          title="Data Anonymisation"
          icon="🛡️"
          active={feature === "anonymise"}
          onClick={() => setFeature("anonymise")}
        />

        <FeatureCard
          title="SUGAM Checklist"
          icon="📋"
          active={feature === "sugam"}
          onClick={() => setFeature("sugam")}
        />

        <FeatureCard
          title="SAE Summary"
          icon="🚨"
          active={feature === "sae"}
          onClick={() => setFeature("sae")}
        />

        <FeatureCard
          title="Meeting Summary"
          icon="🧾"
          active={feature === "meeting"}
          onClick={() => setFeature("meeting")}
        />

        {/* <FeatureCard
          title="CSV Version Compare"
          icon="🗂️"
          active={feature === "csv-compare"}
          onClick={() => setFeature("csv-compare")}
        /> */}
      </div>

      {/* ===== CSV COMPARE ===== */}
      {feature === "csv-compare" && (
        <CsvCompare setOutput={setOutput} />
      )}

      {/* ===== STAGE‑1 DASHBOARD ===== */}
      {dashboardData && (
        <div className="dashboard">
          <Dashboard data={dashboardData} cases={output} />
        </div>
      )}

      {/* ===== STAGE‑2 DASHBOARD ===== */}
      {stage2Data && (
        <Stage2Dashboard data={stage2Data} cases={output} />
      )}

      {/* ===== INPUT + OUTPUT ===== */}
      <InputPanel feature={feature} setOutput={setOutput} setStage2Data={setStage2Data} />
      <OutputPanel output={output} feature={feature} />

    </div>
  );
}

export default App;