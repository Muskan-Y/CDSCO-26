import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000"
});

/* =========================
   STAGE 1 APIs
========================= */

export const anonymiseText = (text) =>
  API.post("/anonymise", { text });

export const summariseSAE = (text) =>
  API.post("/summarise/sae", { text });

export const summariseSUGAM = (text) =>
  API.post("/summarise/sugam", { text });

export const summariseMeeting = (text) =>
  API.post("/summarise/meeting", { text });

export const checkCompleteness = (text) =>
  API.post("/compliance/completeness", { text });

export const processCSV = (feature, file) => {
  const formData = new FormData();
  formData.append("file", file);
  return API.post(`/process/csv?feature=${feature}`, formData);
};

export const compareDocuments = (oldText, newText) =>
  API.post("/compliance/compare", {
    old: { text: oldText },
    new: { text: newText }
  });

export const compareCsv = (oldFile, newFile) => {
  const formData = new FormData();
  formData.append("old_file", oldFile);
  formData.append("new_file", newFile);
  return API.post("/compliance/csv-compare", formData);
};

export const anonymiseCSV = (file) => {
  const formData = new FormData();
  formData.append("file", file);
  return API.post("/anonymise/csv-upload", formData);
};

/* =========================
   STAGE 2 API (FIXED)
========================= */

export const getStage2Evaluation = async () => {
  const res = await API.get("/stage2/evaluation");
  return res.data;
};

export const liveStage2 = async (feature, content) => {
  const res = await API.post("/stage2/live", { feature, content });
  return res.data;
};