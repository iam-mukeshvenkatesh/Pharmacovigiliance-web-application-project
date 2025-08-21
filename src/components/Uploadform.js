import { useState } from 'react';
import axios from 'axios';

const UploadForm = () => {

  const [file, setFile] = useState(null);
  const [caseId, setCaseId] = useState(null);
  const [narrative, setNarrative] = useState("");

  const handleUpload = async () => {

    alert("Upload clicked");
    console.log("Upload button clicked");

    if (!file) {
      alert("Please select a file before uploading.");
      return;

    }
      
    alert(` File to upload: ${file.name}`);

    const formData = new FormData();
    formData.append("file", file);

    try {

      const response = await axios.post("http://localhost:8000/upload", formData, {

        headers: {

          "Content-Type": "multipart/form-data"

        }

      });

      console.log("Upload Success:", response.data);
      setCaseId(response.data.case_id);

    } catch (error) {

      console.error("Upload Error:", error.response ? error.response.data : error.message);

    }

  };

  const generateNarrative = async () => {

    if (!caseId) {

      alert("No case ID found. Upload a file first.");
      return;

    }

    try {

      const caseDataResponse = await axios.get(`http://localhost:8000/case/${caseId}`);
      const caseData = caseDataResponse.data;

      const narrativeRes = await axios.post("http://localhost:8000/narrative", caseData);
      setNarrative(narrativeRes.data.narrative);

    } catch (error) {

      console.error("Narrative Error:", error.response ? error.response.data : error.message);

    }

  };

  return (
    <div className="max-w-xl mx-auto mt-8">
      <input
        type="file"
        accept=".pdf,.txt,.jpg,.jpeg,.png,.json"
        onChange={(e) => {
          console.log("File selected:", e.target.files[0]);
          setFile(e.target.files[0]);
        }}
        className="mb-4"
      />

      <div className="flex space-x-4 mb-4">
        <button
          onClick={handleUpload}
          className="bg-blue-600 text-white px-4 py-2 rounded"
        >
          Upload
        </button>

        <button
          onClick={generateNarrative}
          className="bg-green-600 text-white px-4 py-2 rounded"
          disabled={!caseId}
        >
          Generate Narrative
        </button>
      </div>

      {narrative && (
        <div className="mt-6 p-4 border border-gray-300 rounded bg-white shadow">
          <h2 className="text-xl font-semibold mb-2">Generated Narrative</h2>
          <p className="text-gray-700 whitespace-pre-line">{narrative}</p>
        </div>
      )}
    </div>
  );
};

export default UploadForm;



// This is a React component for an upload form that allows users to upload files and generate narratives based on case data.
// It uses the `useState` hook to manage the state of the file, case ID, and narrative.
// The component includes functions to handle file uploads and narrative generation using Axios for HTTP requests.
// The UI is styled with Tailwind CSS, providing a clean and responsive design.
