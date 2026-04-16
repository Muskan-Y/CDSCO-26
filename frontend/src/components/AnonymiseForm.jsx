import { useState } from "react";
import {
  anonymiseText,
  summariseSAE,
  summariseSUGAM,
  summariseMeeting
} from "../services/api";

export default function AnonymiseForm() {
  const [input, setInput] = useState("");
  const [output, setOutput] = useState("");
  const [mode, setMode] = useState("anonymise");

  const handleSubmit = async () => {
    let res;

    if (mode === "anonymise") {
      res = await anonymiseText(input);
      setOutput(res.data.anonymised_text);
    }

    if (mode === "sae") {
      res = await summariseSAE(input);
      setOutput(res.data.summary);
    }

    if (mode === "sugam") {
      res = await summariseSUGAM(input);
      setOutput(res.data.summary);
    }

    if (mode === "meeting") {
      res = await summariseMeeting(input);
      setOutput(res.data.summary);
    }
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>CDSCO Data Processing Portal</h2>

      <select onChange={e => setMode(e.target.value)}>
        <option value="anonymise">Anonymisation</option>
        <option value="sae">SAE Summary</option>
        <option value="sugam">SUGAM Checklist</option>
        <option value="meeting">Meeting Summary</option>
      </select>

      <br /><br />

      <textarea
        rows="10"
        cols="90"
        placeholder="Paste document text here"
        onChange={e => setInput(e.target.value)}
      />

      <br /><br />

      <button onClick={handleSubmit}>
        Process
      </button>

      <pre style={{
        marginTop: "20px",
        background: "#f4f4f4",
        padding: "10px"
      }}>
        {output}
      </pre>
    </div>
  );
}