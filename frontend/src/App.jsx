import { useState, useEffect } from "react";
import axios from "axios";
import {
  FileText,
  Upload,
  MessageSquare,
  Send,
  Trash2,
  Sparkles,
  Clock,
  Database,
  LoaderCircle
} from "lucide-react";

import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

function App() {
  const [question, setQuestion] = useState("");
  const [documents, setDocuments] = useState([]);
  const [uploading, setUploading] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");
  const [messages, setMessages] = useState([]);
  const [asking, setAsking] = useState(false);
  const [activeTab, setActiveTab] = useState("chat");

  // Fetch uploaded documents
  const fetchDocuments = async () => {
    try {
      const response = await axios.get(`${API_URL}/api/documents/`);
      setDocuments(response.data.documents);
    } catch (err) {
      setError("Unable to load documents. Check whether the backend is running.");
    }
  };

  useEffect(() => {
    fetchDocuments();
  }, []);

  // Upload PDF
  const handleUpload = async (event) => {
    const file = event.target.files[0];

    if (!file) return;

    if (!file.name.toLowerCase().endsWith(".pdf")) {
      setError("Only PDF files are supported.");
      event.target.value = "";
      return;
    }

    setUploading(true);
    setMessage("");
    setError("");

    try {
      const formData = new FormData();
      formData.append("file", file);

      const response = await axios.post(
        `${API_URL}/api/documents/upload`,
        formData
      );

      setMessage(response.data.message || "Document uploaded successfully!");
      await fetchDocuments();

    } catch (err) {
      setError(
        err.response?.data?.detail || "Document upload failed."
      );
    } finally {
      setUploading(false);
      event.target.value = "";
    }
  };

  // Delete document
  const handleDelete = async (filename) => {
    const confirmed = window.confirm(
      `Are you sure you want to delete ${filename}?`
    );

    if (!confirmed) return;

    try {
      await axios.delete(
        `${API_URL}/api/documents/${encodeURIComponent(filename)}`
      );

      setMessage("Document deleted successfully.");
      setError("");
      await fetchDocuments();

    } catch (err) {
      setError(
        err.response?.data?.detail || "Unable to delete document."
      );
    }
  };

  // Ask a question
  const handleAsk = async () => {
    if (!question.trim() || asking) return;

    const userQuestion = question.trim();

    if (documents.length === 0) {
      setError("Please upload a document before asking questions.");
      return;
    }

    setQuestion("");
    setError("");

    setMessages((prev) => [
      ...prev,
      { role: "user", content: userQuestion }
    ]);

    setAsking(true);

    try {
      const response = await axios.post(
        `${API_URL}/api/chat/ask`,
        { question: userQuestion }
      );

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: response.data.answer,
          sources: response.data.sources || [],
          usage: response.data.usage || {},
          responseTime: response.data.response_time_seconds,
          estimatedCost: response.data.estimated_cost_usd,
          model: response.data.model,
          fallback: response.data.fallback_used || false
        }
      ]);

    } catch (err) {
      setError(
        err.response?.data?.detail || "Unable to generate an answer."
      );
    } finally {
      setAsking(false);
    }
  };

  return (
    <div className="app-container">
      <aside className="sidebar">
        <div className="logo">
          <div className="logo-icon">
            <FileText size={24} />
          </div>
          <h2>DocuMind AI</h2>
        </div>

        <div className="sidebar-section">
          <p className="section-label">WORKSPACE</p>

          <div
            className={`sidebar-item ${activeTab === "chat" ? "active" : ""}`}
            onClick={() => setActiveTab("chat")}
          >
            <MessageSquare size={18} />
            <span>Document Chat</span>
          </div>

          <div
            className={`sidebar-item ${activeTab === "documents" ? "active" : ""}`}
            onClick={() => setActiveTab("documents")}
          >
            <Database size={18} />
            <span>My Documents</span>
          </div>
        </div>

        <div className="sidebar-footer">
          <Sparkles size={18} />
          <span>Powered by RAG</span>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <h2>Document Assistant</h2>
            <p>Ask questions and get answers from your documents.</p>
          </div>

          <div className="status-badge">
            <span className="status-dot"></span>
            AI Ready
          </div>
        </header>

        <div className="dashboard">
          <section className="documents-panel">
            <div className="panel-heading">
              <div>
                <h3>Your Documents</h3>
                <p>Upload PDFs to start asking questions.</p>
              </div>
              <FileText size={22} />
            </div>

            <div className="upload-box">
              <div className="upload-icon">
                {uploading ? (
                  <LoaderCircle size={26} className="spin" />
                ) : (
                  <Upload size={26} />
                )}
              </div>

              <h4>{uploading ? "Processing PDF..." : "Upload your PDF"}</h4>

              <p>
                {uploading
                  ? "Extracting, embedding and storing document"
                  : "Select a PDF file to upload"}
              </p>

              <label className="primary-button">
                <Upload size={16} />
                {uploading ? "Uploading..." : "Choose File"}

                <input
                  type="file"
                  accept=".pdf,application/pdf"
                  onChange={handleUpload}
                  disabled={uploading}
                  hidden
                />
              </label>

              <small>PDF files only</small>
            </div>

            {message && (
              <div className="success-message">{message}</div>
            )}

            {error && (
              <div className="error-message">{error}</div>
            )}

            <div className="documents-list">
              <h4>Uploaded Documents ({documents.length})</h4>

              {documents.length === 0 ? (
                <div className="empty-state">
                  <FileText size={30} />
                  <p>Your uploaded documents will appear here.</p>
                </div>
              ) : (
                documents.map((doc) => (
                  <div className="document-item" key={doc.filename}>
                    <FileText size={21} />

                    <div className="document-info">
                      <p title={doc.filename}>{doc.filename}</p>
                      <small>
                        {doc.total_pages} pages · {doc.total_chunks} chunks
                      </small>
                    </div>

                    <button
                      className="delete-button"
                      onClick={() => handleDelete(doc.filename)}
                      title="Delete document"
                    >
                      <Trash2 size={17} />
                    </button>
                  </div>
                ))
              )}
            </div>
          </section>

          {activeTab === "chat" && (
            <section className="chat-panel">
              <div className="chat-header">
                <div className="chat-heading-icon">
                  <Sparkles size={20} />
                </div>

                <div>
                  <h3>Ask DocuMind</h3>
                  <p>Answers grounded in your documents</p>
                </div>
              </div>

              <div className="chat-body">
                {messages.length === 0 ? (
                  <div className="welcome-message">
                    <div className="welcome-icon">
                      <Sparkles size={28} />
                    </div>

                    <h2>Your documents, understood.</h2>

                    <p>
                      Upload a document and ask any question.
                      I'll find relevant information and provide
                      answers with source citations.
                    </p>
                  </div>
                ) : (
                  <div className="messages-container">
                    {messages.map((msg, index) => (
                      <div
                        key={index}
                        className={`message ${msg.role}`}
                      >
                        <div className="message-label">
                          {msg.role === "user" ? "You" : "DocuMind AI"}
                        </div>

                        <div className="message-content">
                          {msg.role === "assistant" ? (
                            <ReactMarkdown remarkPlugins={[remarkGfm]}>
                              {msg.content}
                            </ReactMarkdown>
                          ) : (
                            msg.content
                          )}
                        </div>

                        {msg.role === "assistant" && (
                          <>
                            {msg.sources?.length > 0 && (
                              <div className="sources-section">
                                <h4>Sources</h4>

                                {msg.sources.map((source, i) => (
                                  <div className="source-card" key={i}>
                                    <FileText size={16} />

                                    <div className="source-details">
                                      <p>{source.source || source.filename}</p>
                                      <small>Page {source.page}</small>

                                      {source.snippet && (
                                        <div className="source-snippet">
                                          {source.snippet}
                                        </div>
                                      )}
                                    </div>
                                  </div>
                                ))}
                              </div>
                            )}

                            <div className="usage-info">
                              {msg.responseTime !== undefined && (
                                <span>
                                  <Clock size={13} />
                                  {Number(msg.responseTime).toFixed(2)} sec
                                </span>
                              )}

                              {msg.usage?.total_tokens !== undefined && (
                                <span>
                                  {msg.usage.total_tokens} tokens
                                </span>
                              )}

                              {msg.estimatedCost !== undefined && msg.estimatedCost !== null && (
                                <span>
                                  Est. cost: ${Number(msg.estimatedCost).toFixed(8)} USD
                                </span>
                              )}
                            </div>
                          </>
                        )}
                      </div>
                    ))}

                    {asking && (
                      <div className="typing-indicator">
                        <LoaderCircle size={17} className="spin" />
                        Searching documents and generating answer...
                      </div>
                    )}
                  </div>
                )}
              </div>

              <div className="chat-input-area">
                <input
                  type="text"
                  placeholder="Ask a question about your documents..."
                  value={question}
                  onChange={(e) => setQuestion(e.target.value)}
                  onKeyDown={(e) => {
                    if (e.key === "Enter") handleAsk();
                  }}
                  disabled={asking}
                />

                <button
                  className="send-button"
                  onClick={handleAsk}
                  disabled={!question.trim() || asking}
                >
                  {asking ? (
                    <LoaderCircle size={18} className="spin" />
                  ) : (
                    <Send size={18} />
                  )}
                </button>
              </div>

              <div className="chat-footer">
                <Clock size={13} />
                <span>AI-generated answers may need verification.</span>
              </div>
            </section>
          )}
        </div>
      </main>
    </div>
  );
}

export default App;