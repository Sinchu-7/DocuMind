import React from 'react';
import axios from 'axios';

const UploadPage: React.FC = () => {
  const [file, setFile] = React.useState<File | null>(null);
  const [status, setStatus] = React.useState<string>('');
  const [progress, setProgress] = React.useState<number>(0);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
    }
  };

  const upload = async () => {
    if (!file) return;
    setStatus('Uploading...');
    const formData = new FormData();
    formData.append('file', file);
    try {
      await axios.post('/ingest/ingest', formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
        onUploadProgress: (ev) => {
          if (ev.total) {
            const percent = Math.round((ev.loaded * 100) / ev.total);
            setProgress(percent);
          }
        },
      });
      setStatus('Ingestion completed');
    } catch (err) {
      setStatus('Error during upload');
    }
  };

  return (
    <div className="p-4">
      <h2 className="text-xl font-bold mb-4">Upload PDF Document</h2>
      <input type="file" accept="application/pdf" onChange={handleFileChange} />
      <button
        className="ml-2 px-4 py-2 bg-blue-600 text-white rounded"
        onClick={upload}
        disabled={!file}
      >
        Upload
      </button>
      {status && <p className="mt-2">{status}</p>}
      {progress > 0 && progress < 100 && (
        <div className="mt-2 w-full bg-gray-200 h-2 rounded">
          <div
            className="bg-blue-600 h-2 rounded"
            style={{ width: `${progress}%` }}
          ></div>
        </div>
      )}
    </div>
  );
};

export default UploadPage;
