import { useState, useEffect } from "react";
import "./App.css";

function App() {
  const [books, setBooks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");
  const [refresh, setRefresh] = useState(0);
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [user, setUser] = useState(null);
  const [loans, setLoans] = useState([]);


  useEffect(() => {
    fetch("http://localhost:8000/api/books/")
      .then((res) => {
        if (!res.ok) throw new Error("Server replied " + res.status);
        return res.json();
      })
      .then((data) => {
        setBooks(data.books || []);
        setLoading(false);
      })
      .catch(() => {
        setError("Could not load books. Is Django running?");
        setLoading(false);
      });
  }, [refresh]);
 
  useEffect(() => {
    if (user && user.is_staff) {
      fetch("http://localhost:8000/api/loan/", { credentials: "include" })
        .then((res) => {
          if (!res.ok) throw new Error("Server replied " + res.status);
          return res.json();
        })
        .then((data) => setLoans(data.loans || []))
        .catch(() => setLoans([]));
    }
  }, [user, refresh]);


  function handleLogin(e) {
    e.preventDefault();
    setMessage("");
    fetch("http://localhost:8000/api/login/", {
      method: "POST",
      credentials: "include",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username, password }),
    })
      .then((res) => res.json())
      .then((data) => {
        if (data.username) setUser(data);
        setMessage(data.message || data.error || "");
      })
      .catch(() => setMessage("Could not log in. Is Django running?"));
  }
  
  function loan(bookid) {
    fetch("http://localhost:8000/api/loan/", {
      method: "POST",
      credentials: "include",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ book_id: bookid }),
    })
      .then((res) => res.json())
      .then((data) => {
        setMessage(data.message || data.error);
        setRefresh((current) => current + 1);
      })
      .catch(() => setMessage("Could not process the loan."));
  }

  if (loading) return <main className="status-page">Loading books...</main>;
  if (error) return <main className="status-page error-page">{error}</main>;

    return (
    <main className="app-shell">
      <header className="app-header">
        <div>
          <p className="eyebrow">Ouidah Library</p>
          <h1>Book catalogue</h1>
        </div>
        
        {user ? (
          <p className="account">Signed in as <strong>{user.username}</strong></p>
        ) : (
          <form className="login-form" onSubmit={handleLogin}>
            <input
              aria-label="Username"
              placeholder="Username"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
            />
            <input
              aria-label="Password"
              type="password"
              placeholder="Password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
            />
            <button type="submit">Log in</button>
          </form>
        )}
      </header>

      {message && <p className="notice" role="status">{message}</p>}

      {user && user.is_staff && (
        <section className="loans-panel">
          <h2>Active loans</h2>
          {loans.length ? (
            <ul className="loans-list">
              {loans.map((loanRecord) => (
                <li key={loanRecord.id}>
                  <strong>{loanRecord.member__name}</strong>
                  <span>{loanRecord.book__title}</span>
                </li>
              ))}
            </ul>
          ) : (
            <p className="empty-state">No active loans.</p>
          )}
        </section>
      )}

      <section className="catalogue" aria-label="Available books">
        {books.length ? (
          <ul className="book-grid">
            {books.map((book) => (
              <li className="book-card" key={book.id}>
                <div className="book-details">
                  <h2>{book.title}</h2>
                  <p>by {book.author}</p>
                </div>
                <div className="book-action">
                  <span className={book.available ? "status available" : "status on-loan"}>
                    {book.available ? "Available" : "On loan"}
                  </span>
                  {book.available && (
                    <button onClick={() => loan(book.id)}>Loan</button>
                  )}
                </div>
              </li>
            ))}
          </ul>
        ) : (
          <p className="empty-state">No books found.</p>
        )}
      </section>
    </main>
  );
}
          


export default App;
