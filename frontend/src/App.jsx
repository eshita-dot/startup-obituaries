import { useState } from 'react'
import SearchBar from './components/SearchBar'
import Graveyard from './components/Graveyard'
import CompanyDrawer from './components/CompanyDrawer'
import LoadingGhost from './components/LoadingGhost'
import { searchIdea } from './api'

const CAUSES = ['NO PMF', 'RAN OUT OF MONEY', 'COMPETITION', 'BAD TIMING', 'REGULATORY', 'FOUNDER CONFLICT', 'PIVOT', 'UNKNOWN']

export default function App() {
  const [loading, setLoading]       = useState(false)
  const [error, setError]           = useState(null)
  const [results, setResults]       = useState(null)
  const [currentIdea, setCurrentIdea] = useState('')
  const [selected, setSelected]     = useState(null)

  const hasResults = results !== null
  const isIdle     = !hasResults && !loading && !error

  async function handleSearch(idea) {
    setLoading(true)
    setError(null)
    setResults(null)
    setCurrentIdea(idea)
    setSelected(null)
    try {
      const data = await searchIdea(idea)
      setResults(data)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  function handleReset() {
    setResults(null)
    setError(null)
    setCurrentIdea('')
    setSelected(null)
  }

  return (
    <div style={{ minHeight: '100vh', background: '#09090B', color: '#FAFAFA', overflowX: 'hidden', position: 'relative' }}>

      {/* ── Noise texture ─────────────────────────── */}
      <svg
        aria-hidden="true"
        style={{
          position: 'fixed', inset: 0, width: '100%', height: '100%',
          opacity: 0.04, pointerEvents: 'none', mixBlendMode: 'overlay', zIndex: 999,
        }}
      >
        <filter id="noise-filter">
          <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="4" stitchTiles="stitch" />
          <feColorMatrix type="saturate" values="0" />
        </filter>
        <rect width="100%" height="100%" filter="url(#noise-filter)" />
      </svg>

      {/* ── Nav ───────────────────────────────────── */}
      <nav style={{
        borderBottom: '2px solid #1A1A1D',
        padding: '18px 32px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'space-between',
        position: 'sticky',
        top: 0,
        background: 'rgba(9,9,11,0.97)',
        backdropFilter: 'blur(8px)',
        zIndex: 40,
      }}>
        <button
          onClick={handleReset}
          style={{
            fontSize: '11px', fontWeight: 700, textTransform: 'uppercase',
            letterSpacing: '0.12em', color: '#FAFAFA', background: 'none',
            border: 'none', cursor: 'pointer', fontFamily: 'inherit',
            transition: 'color 0.2s',
          }}
          onMouseEnter={e => e.currentTarget.style.color = '#DFE104'}
          onMouseLeave={e => e.currentTarget.style.color = '#FAFAFA'}
        >
          † STARTUP OBITUARIES
        </button>
        <span style={{
          fontSize: '11px', fontWeight: 700, textTransform: 'uppercase',
          letterSpacing: '0.12em', color: '#3F3F46',
        }}>
          INDIA &amp; GLOBAL · EST. 2000
        </span>
      </nav>

      {/* ── Hero (idle only) ──────────────────────── */}
      {isIdle && (
        <section style={{ padding: '56px 32px 40px' }}>
          <h1 style={{
            fontWeight: 700,
            textTransform: 'uppercase',
            lineHeight: 0.85,
            letterSpacing: '-0.03em',
            fontSize: 'clamp(3.5rem, 11vw, 11rem)',
            marginBottom: '28px',
            userSelect: 'none',
          }}>
            STARTUP<br />
            <span style={{ color: '#1C1C1F' }}>OBITUARIES</span>
          </h1>

          <div style={{ display: 'flex', flexWrap: 'wrap', gap: '24px', alignItems: 'flex-start' }}>
            <p style={{
              color: '#A1A1AA',
              fontSize: 'clamp(1rem, 2.2vw, 1.4rem)',
              lineHeight: 1.45,
              maxWidth: '420px',
              fontWeight: 400,
            }}>
              Enter an idea. Find every startup that died trying it — causes, patterns, post-mortems.
            </p>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '4px', paddingTop: '4px' }}>
              <span style={{ fontSize: '11px', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.12em', color: '#3F3F46' }}>
                196 INDIA
              </span>
              <span style={{ fontSize: '11px', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.12em', color: '#3F3F46' }}>
                103 GLOBAL
              </span>
            </div>
          </div>
        </section>
      )}

      {/* Compact context when results / loading */}
      {!isIdle && (
        <div style={{ padding: '20px 32px 0' }}>
          <p style={{
            fontSize: '11px', fontWeight: 700, textTransform: 'uppercase',
            letterSpacing: '0.12em',
            color: loading ? '#52525B' : '#3F3F46',
          }}>
            {loading ? 'SEARCHING THE ARCHIVE…' : `OBITUARIES FOR "${currentIdea.toUpperCase()}"`}
          </p>
        </div>
      )}

      {/* ── Search bar ────────────────────────────── */}
      <div style={{ padding: '0 32px' }}>
        <SearchBar onSearch={handleSearch} loading={loading} />
      </div>

      {/* ── Idle causes marquee ───────────────────── */}
      {isIdle && (
        <div
          style={{ borderTop: '2px solid #1A1A1D', borderBottom: '2px solid #1A1A1D', overflow: 'hidden', padding: '14px 0' }}
          aria-hidden="true"
        >
          <div className="marquee-track">
            {[...CAUSES, ...CAUSES].map((c, i) => (
              <span key={i} style={{
                fontSize: '10px', fontWeight: 700, textTransform: 'uppercase',
                letterSpacing: '0.14em', color: '#2A2A2E',
                whiteSpace: 'nowrap', paddingRight: '48px',
              }}>
                {c} ·
              </span>
            ))}
          </div>
        </div>
      )}

      {/* ── Content ───────────────────────────────── */}
      <main style={{ paddingBottom: '120px' }}>
        {loading && <LoadingGhost />}

        {error && (
          <div style={{
            margin: '48px 32px 0',
            border: '2px solid rgba(239,68,68,0.25)',
            padding: '28px 32px',
          }}>
            <p style={{ fontSize: '10px', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.14em', color: '#EF4444', marginBottom: '8px' }}>
              ERROR
            </p>
            <p style={{ color: '#FCA5A5', fontSize: '15px' }}>{error}</p>
          </div>
        )}

        {results && !loading && (
          <Graveyard data={results} idea={currentIdea} onSelect={setSelected} />
        )}

        {isIdle && (
          <div style={{ padding: '56px 32px', textAlign: 'center' }}>
            <p style={{ fontSize: '10px', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.14em', color: '#1C1C1F' }}>
              SEARCH THE ARCHIVE TO READ THEIR STORIES
            </p>
          </div>
        )}
      </main>

      <CompanyDrawer company={selected} onClose={() => setSelected(null)} />
    </div>
  )
}
