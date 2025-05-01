import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { userLogin } from "../../services/apiService";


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
      await userLogin(username, password);
      
      navigate('/pets');
      
    } catch (err) {
      setError('Invalid username or password');
    }


  };

  const oauthLogin = (provider: "google" | "github") => {
    window.location.href = `http://localhost:5000/api/oauth/${provider}/login`;
  };

  return (
    <div
      style={{
        maxWidth: "400px",
        margin: "50px auto",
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

        <p className="flex flex-col gap-3">
          <button className="btn btn-primary" onClick={() => oauthLogin("google")}> Login with Google </button>

          <button className="btn btn-primary" onClick={() => oauthLogin("github")}> Login with GitHub </button>
        </p>
      </form>
    </div>
  );
}
