
import { useState } from "react";
import PageHeader from "../components/PageHeader";
import CodeViewer from "../components/CodeViewer";
import API_BASE_URL from "../services/api";

const API = `${API_BASE_URL}/api/pdf`;

export default function PDFToExcel() {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");
  const [showCode, setShowCode] = useState(false);

  async function handleProcess() {
    if (!file) {
      setError("Please select a PDF file first.");
      return;
    }

    setLoading(true);
    setError("");
    setMessage("");

    try {
      const formData = new FormData();
      formData.append("file", file);

      const response = await fetch(`${API}/process`, {
        method: "POST",
        body: formData
      });

      if (!response.ok) {
        const data = await response.json();
        throw new Error(data.detail || "PDF processing failed.");
      }

      const blob = await response.blob();
      const url = window.URL.createObjectURL(blob);

      const link = document.createElement("a");
      link.href = url;
      link.download = file.name.replace(/\.pdf$/i, "") + "_extracted.xlsx";

      document.body.appendChild(link);
      link.click();
      link.remove();

      window.URL.revokeObjectURL(url);

      setMessage("PDF processed successfully! Your Excel file has been downloaded.");
    } catch (err) {
      setError(err.message || "Something went wrong.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <>
      <PageHeader
        title="PDF to Excel"
        subtitle="Extract information from PDF documents and convert it into Excel spreadsheets."
      />

      <div className="panel">
        <div className="large-icon">📄</div>

        <h2>PDF Extraction</h2>

        <p className="muted">
          Upload a PDF document. The Python processing pipeline
          will extract its contents and generate an Excel file.
        </p>

        <div className="upload-section">
          <label htmlFor="pdf-upload">Select PDF File</label>

          <input
            id="pdf-upload"
            type="file"
            accept=".pdf,application/pdf"
            onChange={(e) => {
              setFile(e.target.files[0] || null);
              setError("");
              setMessage("");
            }}
          />

          {file && (
            <p className="muted">
              Selected file: {file.name}
            </p>
          )}
        </div>

        <button
          className="primary-button"
          onClick={handleProcess}
          disabled={!file || loading}
        >
          {loading ? "Processing PDF..." : "Process PDF"}
        </button>

        {error && (
          <div className="error-message">
            {error}
          </div>
        )}

        {message && (
          <div className="info-box">
            {message}
          </div>
        )}
      </div>

      <div className="panel">
        <h3>Implementation</h3>
        <p className="muted">
          View the Python source code used for PDF extraction.
        </p>

        <button
          className="primary-button"
          onClick={() => setShowCode(!showCode)}
        >
          {showCode ? "Hide Code" : "View Code"}
        </button>

        {showCode && (
          <CodeViewer
            taskId="pdf"
            onClose={() => setShowCode(false)}
          />
        )}
      </div>
    </>
  );
}
