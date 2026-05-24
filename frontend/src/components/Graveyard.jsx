import Tombstone from './Tombstone'

export default function Graveyard({ data, idea, onSelect }) {
  const { companies, pattern_summary, top_killers, total_found } = data

  if (!companies.length) {
    return (
      <div style={{ padding: '80px 32px', display: 'flex', flexDirection: 'column', gap: '24px' }}>
        {/* Decorative zero */}
        <div style={{
          fontSize: 'clamp(6rem, 20vw, 14rem)',
          fontWeight: 700,
          lineHeight: 1,
          letterSpacing: '-0.05em',
          color: '#1A1A1D',
          userSelect: 'none',
        }} aria-hidden="true">
          0
        </div>
        <div>
          <p style={{ fontSize: 'clamp(1.5rem, 5vw, 3rem)', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '-0.02em', color: '#3F3F46', marginBottom: '12px' }}>
            OBITUARIES FOUND
          </p>
          <p style={{ fontSize: '14px', color: '#52525B', maxWidth: '360px', lineHeight: 1.6 }}>
            Either this idea is truly novel — or no one has been buried trying it yet.
          </p>
        </div>
      </div>
    )
  }

  return (
    <div>
      {/* ── Stats marquee ──────────────────────────── */}
      <div
        style={{ borderTop: '2px solid #1A1A1D', borderBottom: '2px solid #1A1A1D', overflow: 'hidden', padding: '14px 0' }}
        aria-hidden="true"
      >
        <div className="marquee-track-fast">
          {[1, 2].map(rep => (
            <div key={rep} style={{ display: 'flex', alignItems: 'center', flexShrink: 0 }}>
              <StatChip accent>{total_found} DEAD</StatChip>
              <Dot />
              <StatChip>{idea.toUpperCase()} GRAVEYARD</StatChip>
              <Dot />
              {top_killers.map(k => (
                <span key={k}>
                  <StatChip>{k}</StatChip>
                  <Dot />
                </span>
              ))}
              <StatChip>INDIA &amp; GLOBAL</StatChip>
              <Dot />
            </div>
          ))}
        </div>
      </div>

      {/* ── Pattern analysis ───────────────────────── */}
      {pattern_summary && (
        <div style={{
          borderBottom: '2px solid #1A1A1D',
          padding: '40px 32px',
          position: 'relative',
          overflow: 'hidden',
        }}>
          {/* Decorative background number */}
          <div style={{
            position: 'absolute',
            right: '24px',
            top: '50%',
            transform: 'translateY(-50%)',
            fontSize: 'clamp(5rem, 15vw, 11rem)',
            fontWeight: 700,
            lineHeight: 1,
            letterSpacing: '-0.05em',
            color: '#111115',
            userSelect: 'none',
            pointerEvents: 'none',
          }} aria-hidden="true">
            {total_found}
          </div>

          <p style={{
            fontSize: '10px', fontWeight: 700, textTransform: 'uppercase',
            letterSpacing: '0.14em', color: '#DFE104', marginBottom: '16px',
          }}>
            PATTERN ANALYSIS — {idea.toUpperCase()}
          </p>

          <p style={{
            fontSize: 'clamp(1rem, 2.5vw, 1.4rem)',
            color: '#D4D4D8',
            lineHeight: 1.55,
            maxWidth: '640px',
            fontWeight: 400,
            marginBottom: '20px',
          }}>
            {pattern_summary}
          </p>

          {top_killers.length > 0 && (
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '8px' }}>
              {top_killers.map(k => (
                <span key={k} style={{
                  border: '2px solid #DFE104',
                  color: '#DFE104',
                  fontSize: '10px',
                  fontWeight: 700,
                  textTransform: 'uppercase',
                  letterSpacing: '0.12em',
                  padding: '6px 16px',
                }}>
                  {k}
                </span>
              ))}
            </div>
          )}
        </div>
      )}

      {/* ── Count label ────────────────────────────── */}
      <div style={{ padding: '20px 32px 0', display: 'flex', alignItems: 'center', gap: '12px' }}>
        <div style={{ flex: 1, height: '1px', background: '#1A1A1D' }} />
        <span style={{
          fontSize: '10px', fontWeight: 700, textTransform: 'uppercase',
          letterSpacing: '0.14em', color: '#3F3F46', whiteSpace: 'nowrap',
        }}>
          {total_found} OBITUAR{total_found === 1 ? 'Y' : 'IES'}
        </span>
        <div style={{ flex: 1, height: '1px', background: '#1A1A1D' }} />
      </div>

      {/* ── Card grid (hairline dividers) ──────────── */}
      <div style={{
        margin: '16px 0 0',
        display: 'grid',
        gridTemplateColumns: 'repeat(auto-fill, minmax(240px, 1fr))',
        gap: '1px',
        background: '#1A1A1D',
        border: '1px solid #1A1A1D',
      }}>
        {companies.map((company, i) => (
          <Tombstone
            key={`${company.name}-${i}`}
            company={company}
            index={i}
            onClick={onSelect}
          />
        ))}
      </div>
    </div>
  )
}

function StatChip({ children, accent }) {
  return (
    <span style={{
      fontSize: '10px',
      fontWeight: 700,
      textTransform: 'uppercase',
      letterSpacing: '0.12em',
      color: accent ? '#DFE104' : '#3F3F46',
      whiteSpace: 'nowrap',
      paddingRight: '16px',
      flexShrink: 0,
    }}>
      {children}
    </span>
  )
}

function Dot() {
  return (
    <span style={{
      color: '#27272A',
      fontSize: '10px',
      fontWeight: 700,
      paddingRight: '16px',
      flexShrink: 0,
    }}>
      ·
    </span>
  )
}
