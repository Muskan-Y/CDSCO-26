import { useState } from "react";
import {
  anonymiseText,
  summariseSAE,
  summariseSUGAM,
  summariseMeeting,
  anonymiseCSV,
  processCSV,
  checkCompleteness
} from "../services/api";

export default function InputPanel({ feature, setOutput, setStage2Data }) {
  const [text, setText] = useState("");
  const [file, setFile] = useState(null);

  const HELPERS = {
    anonymise:
      "Paste raw clinical or regulatory text containing PII/PHI for anonymisation.",
    sae:
      "Paste SAE case narrative describing the event, seriousness, outcome, and hospitalisation.",
    sugam:
      "Paste SUGAM application checklist text (protocol, EC approval, consent, etc.).",
    meeting:
      "Paste meeting transcript or minutes containing decisions and action items.",
    completeness:
      "Paste full application text to evaluate completeness against mandatory regulatory requirements."
  };

  const handleFileUpload = (e) => {
    const uploaded = e.target.files[0];
    setFile(uploaded);

    if (!uploaded) {
      setText("");
      return;
    }

    const isTxt =
      uploaded.type === "text/plain" ||
      uploaded.name.toLowerCase().endsWith(".txt");

    if (isTxt) {
      const reader = new FileReader();
      reader.onload = (ev) => setText(ev.target.result);
      reader.readAsText(uploaded);
    }
  };

  const handleProcess = async () => {
    let response;
    let finalOutput;

    try {
      const isCsv =
        file &&
        (file.type === "text/csv" || file.name.toLowerCase().endsWith(".csv"));

      /* ===============================
         ✅ CSV FLOW (STRICT & SAFE)
         =============================== */
      if (isCsv) {
        const fileText = await file.text();

        const stage2Meta = {
          feature,
          inputSource: file.name ? `File: ${file.name}` : "CSV upload",
          rawInput: fileText,
          fileName: file.name || null
        };

        if (feature === "anonymise") {
          response = await anonymiseCSV(file);
          finalOutput = response.data.rows;
        } else {
          response = await processCSV(feature, file);
          finalOutput = response.data.rows ?? response.data;
        }

        if (response?.data?.stage2_live) {
          setStage2Data({
            ...stage2Meta,
            stage2_live: response.data.stage2_live,
            duplicates: response.data.duplicates || null
          });
        }

        setOutput(finalOutput ?? "No output generated.");
        return;
      }

      const textToProcess =
        file && file.name.toLowerCase().endsWith(".txt")
          ? await file.text()
          : text;

      const stage2Meta = {
        feature,
        inputSource: file?.name ? `File: ${file.name}` : "Text paste",
        rawInput: textToProcess || text,
        fileName: file?.name || null
      };

      if (feature === "anonymise") {
        response = await anonymiseText(textToProcess || text);
        finalOutput = response.data.anonymised_text;
      } else if (feature === "sae") {
        response = await summariseSAE(textToProcess || text);
        finalOutput = response.data.summary;
      } else if (feature === "sugam") {
        response = await summariseSUGAM(textToProcess || text);
        finalOutput = response.data.summary;
      } else if (feature === "meeting") {
        response = await summariseMeeting(textToProcess || text);
        finalOutput = response.data.summary;
      } else if (feature === "completeness") {
        response = await checkCompleteness(textToProcess || text);
        finalOutput = response.data;
      }

      if (response?.data?.stage2_live) {
        setStage2Data({
          ...stage2Meta,
          stage2_live: response.data.stage2_live
        });
      }

      setOutput(finalOutput ?? "No output generated.");
    } catch (err) {
      console.error(err);
      setOutput("Error processing request.");
    }
  };

  return (
    <>
      {/* ✅ Per‑feature helper text */}
      <p
        style={{
          background: "#eef2ff",
          padding: "10px",
          borderRadius: "6px",
          fontSize: "14px",
          color: "#1e3a8a",
          marginBottom: "10px"
        }}
      >
        {HELPERS[feature]}
      </p>

      <textarea
        rows="6"
        cols="100"
        placeholder="Paste text or upload a file"
        value={text}
        onChange={(e) => setText(e.target.value)}
      />

      <br /><br />

      <input
        type="file"
        accept=".txt,.csv"
        onChange={handleFileUpload}
      />

      <br /><br />

      <button onClick={handleProcess}>Process</button>
    </>
  );
}