import { useState } from "react";

export default function CsvCompare({ setOutput }) {
  const [oldFile, setOldFile] = useState(null);
  const [newFile, setNewFile] = useState(null);

  const handleCompare = async () => {
    if (!oldFile || !newFile) {
      alert("Upload both CSV files");
      return;
    }

    const formData = new FormData();
    formData.append("old_file", oldFile);
    formData.append("new_file", newFile);

    const res = await fetch("http://127.0.0.1:8000/compare/csv", {
      method: "POST",
      body: formData
    });

    const data = await res.json();
    setOutput(data);
  };

  return (
    <div style={{ border: "1px solid #ccc", padding: "16px", marginTop: "20px" }}>
      <h3>📂 CSV Version Comparison</h3>

      <input type="file" accept=".csv" onChange={e => setOldFile(e.target.files[0])} />
      <br /><br />
      <input type="file" accept=".csv" onChange={e => setNewFile(e.target.files[0])} />
      <br /><br />

      <button onClick={handleCompare}>Compare CSV Versions</button>
    </div>
  );
}