const SOURCE_LABELS = {
  india_db:   '🇮🇳 INDIA',
  global_db:  '🌍 GLOBAL',
  crunchbase: 'CRUNCHBASE',
  wikidata:   'WIKI',
  inc42:      'INC42',
  failory:    'FAILORY',
  web:        'WEB',
}

export default function Tombstone({ company, index, onClick }) {
  return (
    <div
      className="tombstone-card tombstone-enter"
      style={{
        padding: '24px',
        animationDelay: `${Math.min(index * 0.05, 0.6)}s`,
      }}
      onClick={() => onClick(company)}
    >
      {/* ── Meta row ─────────────────────────────── */}
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '18px' }}>
        <span className="tombstone-meta">
          {SOURCE_LABELS[company.source] || company.source.toUpperCase()}
        </span>
        {company.died && (
          <span className="tombstone-meta tombstone-mono">
            †{company.died}
          </span>
        )}
      </div>

      {/* ── Company name ─────────────────────────── */}
      <h3 className="tombstone-name" style={{ marginBottom: '12px' }}>
        {company.name}
      </h3>

      {/* ── Dates + funding ──────────────────────── */}
      <div className="tombstone-dates tombstone-mono" style={{ marginBottom: '16px' }}>
        {company.founded || '?'} — {company.died || '?'}
        {company.funding_raised && (
          <span className="tombstone-funding"> · {company.funding_raised}</span>
        )}
      </div>

      {/* ── Epitaph (hover reveal) ───────────────── */}
      {company.epitaph && (
        <div className="tombstone-epitaph" style={{ marginBottom: '12px' }}>
          "{company.epitaph}"
        </div>
      )}

      {/* ── Cause ────────────────────────────────── */}
      <div className="tombstone-cause">
        {company.cause_of_death}
      </div>
    </div>
  )
}
