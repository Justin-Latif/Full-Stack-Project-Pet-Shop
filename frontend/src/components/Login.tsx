import { useState } from "react";
import { useNavigate } from "react-router-dom";

export default function Login() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const navigate = useNavigate();

  const handleLogin = async (e: React.FormEvent) => {
    e.preventDefault();

    // Simple validation
    if (!username || !password) {
      setError("Please enter both username and password");
      return;
    }

    try {
      // Replace with your actual API call
      // const response = await axios.post('/api/login', { username, password });

      // For demo purposes, we'll simulate a successful login
      setTimeout(() => {
        navigate("/pets"); // Redirect to pets page
      }, 500);
    } catch (err) {
      setError("Invalid credentials");
    }
  };

  return (
    <div
      style={{
        display: "flex",
        justifyContent: "content",
        alignItems: "center",
        padding: "20px",
        border: "1px solid #ddd",
      }}
    >
      <h2>Login to Adopt!</h2>
      {error && <p style={{ color: "red" }}>{error}</p>}
      <form onSubmit={handleLogin}>
        <div style={{ marginBottom: "15px" }}>
          <label>Username:</label>
          <input
            type="text"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            style={{ width: "90%", padding: "8px" }}
          />
        </div>
        <div style={{ marginBottom: "15px" }}>
          <label>Password:</label>
          <input
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            style={{ width: "90%", padding: "8px" }}
          />
        </div>
        <button
          type="submit"
          style={{
            padding: "8px 15px",
            background: "#007bff",
            color: "white",
            border: "none",
          }}
        >
          Login
        </button>
      </form>
    </div>
  );
}
