const WORDS = ['SEARCHING', 'DIGGING', 'EXCAVATING', 'RESEARCHING', 'INVESTIGATING', 'UNEARTHING', 'ANALYZING']

export default function LoadingGhost() {
  return (
    <div style={{ paddingTop: '64px', paddingBottom: '32px' }}>

      {/* ── Kinetic marquee ────────────────────────── */}
      <div
        style={{ overflow: 'hidden', borderTop: '2px solid #1A1A1D', borderBottom: '2px solid #1A1A1D', padding: '20px 0' }}
        aria-hidden="true"
      >
        <div className="marquee-track-fast">
          {[...WORDS, ...WORDS, ...WORDS].map((w, i) => (
            <span key={i} style={{
              fontWeight: 700,
              textTransform: 'uppercase',
              letterSpacing: '-0.02em',
              fontSize: 'clamp(1.5rem, 5vw, 3.5rem)',
              color: i % 7 === 0 ? '#DFE104' : '#1C1C1F',
              whiteSpace: 'nowrap',
              paddingRight: 'clamp(16px, 3vw, 40px)',
              flexShrink: 0,
              lineHeight: 1,
            }}>
              {w} ·
            </span>
          ))}
        </div>
      </div>

      {/* ── Status line ────────────────────────────── */}
      <div style={{ padding: '40px 32px', display: 'flex', alignItems: 'baseline', gap: '20px' }}>
        <p style={{
          fontSize: '11px', fontWeight: 700, textTransform: 'uppercase',
          letterSpacing: '0.14em', color: '#52525B',
        }}>
          SEARCHING THE ARCHIVE
        </p>

        {/* Pulsing dots */}
        <div style={{ display: 'flex', gap: '6px', alignItems: 'center' }}>
          {[0, 1, 2].map(i => (
            <div key={i} style={{
              width: '4px',
              height: '4px',
              borderRadius: 0,
              background: '#DFE104',
              animation: `pulse-dot 1.2s ease-in-out ${i * 0.2}s infinite`,
            }} />
          ))}
        </div>

        <span style={{
          fontSize: '10px', fontWeight: 700, textTransform: 'uppercase',
          letterSpacing: '0.12em', color: '#27272A',
        }}>
          MAY TAKE UP TO 30 SECONDS
        </span>
      </div>
    </div>
  )
}
