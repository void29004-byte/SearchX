import React, { useState } from "react";
import { Search, Moon, Sun, Sparkles, ExternalLink } from "lucide-react";
import "./App.css";

export default function App() {
  const [query, setQuery] = useState("");
  const [darkMode, setDarkMode] = useState(false);
  const [results, setResults] = useState([]);
  const [images, setImages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleSearch(event) {
    event.preventDefault();

    const searchQuery = query.trim();
    if (!searchQuery || loading) return;

    setLoading(true);
    setError("");
    setResults([]);
    setImages([]);

    try {
      const response = await fetch(
        `https://searchx-y4wr.onrender.com/api/search?q=${encodeURIComponent(searchQuery)}&page=1&count=10`
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Search failed. Please try again.");
      }

      setResults(data.results || []);
      setImages(data.images || []);
    } catch (err) {
      setError(err.message || "Unable to connect to SearchX backend.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className={darkMode ? "app dark" : "app"}>
      <header className="navbar">
        <a className="logo" href="/" aria-label="SearchX home">
          Search<span className="logo-x">X</span>
        </a>

        <div className="nav-right">
          <button className="icon-btn" type="button" title="AI features coming soon">
            <Sparkles size={19} />
          </button>

          <button
            className="icon-btn"
            type="button"
            onClick={() => setDarkMode((value) => !value)}
          >
            {darkMode ? <Sun size={20} /> : <Moon size={20} />}
          </button>

          <div className="profile-btn">V</div>
        </div>
      </header>

      <main className="main-content">
        <section className="hero">
          <h1>Search<span className="logo-x">X</span></h1>
          <p className="tagline">Explore the web. Discover more.</p>

          <form className="search-container" onSubmit={handleSearch}>
            <Search size={21} className="search-icon" />

            <input
              type="search"
              placeholder="Search anything..."
              value={query}
              onChange={(event) => setQuery(event.target.value)}
            />

            {query && (
              <button
                type="button"
                className="clear-btn"
                onClick={() => setQuery("")}
              >
                ×
              </button>
            )}

            <button type="submit" className="search-btn" disabled={loading}>
              {loading ? "Searching..." : "Search"}
            </button>
          </form>

          <div className="quick-links">
            {["Technology", "Artificial Intelligence", "Programming", "Science"].map((topic) => (
              <button key={topic} type="button" onClick={() => setQuery(topic)}>
                {topic}
              </button>
            ))}
          </div>
        </section>

        <section className="results-section">
            {!loading && images.length > 0 && (
              <div className="image-results">
                <h2>Images</h2>

                <div className="image-grid">
                  {images.map((image, index) => {
                    const imageUrl =
                      typeof image === "string" ? image : image.url;

                  if (!imageUrl) return null;

                  return (
                    <a
                      href={imageUrl}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="image-card"
                      key={index}
                    >
                      <img
                        src={imageUrl}
                        alt={typeof image === "string" ? query : image.description || query}
                        loading="lazy"
                      />
                    </a>
                  );
                })}
              </div>
            </div>
          )}
          {loading && <p className="status-message">Searching the web...</p>}

          {error && <p className="error-message">{error}</p>}

          {!loading && results.length > 0 && (
            <>
              <p className="results-count">
                About {results.length} results for "{query}"
              </p>

              {results.map((result, index) => (
                <article className="result-card" key={`${result.url}-${index}`}>
                  <a
                    className="result-url"
                    href={result.url}
                    target="_blank"
                    rel="noopener noreferrer"
                  >
                    {result.displayed_url}
                    <ExternalLink size={13} />
                  </a>

                  <h2>
                    <a
                      href={result.url}
                      target="_blank"
                      rel="noopener noreferrer"
                    >
                      {result.title}
                    </a>
                  </h2>

                  <p>{result.description}</p>
                </article>
              ))}
            </>
          )}

          {!loading && !error && query.trim() && results.length === 0 && (
            <p className="status-message">No results yet. Try another search.</p>
          )}
        </section>
      </main>

      <footer className="footer">
        <p>SearchX © 2026</p>
        <p>Built to make searching smarter.</p>
      </footer>
      <footer className="team-footer">
        <p>
        Founder: <strong>Void</strong>
        </p>
        <p>
          Co-Founder: <strong>Yashesh Sharma</strong>
        </p>
      </footer>
    </div>
  );
}