import { useState } from 'react'
import ReportModal from './ReportModal'

const CAUSE_COLORS = {
  'No PMF':           { bg: 'rgba(239,68,68,0.08)',   border: 'rgba(239,68,68,0.2)',   text: '#fca5a5' },
  'Ran out of money': { bg: 'rgba(34,197,94,0.07)',   border: 'rgba(34,197,94,0.2)',   text: '#86efac' },
  'Competition':      { bg: 'rgba(59,130,246,0.08)',  border: 'rgba(59,130,246,0.2)',  text: '#93c5fd' },
  'Bad timing':       { bg: 'rgba(249,115,22,0.08)',  border: 'rgba(249,115,22,0.2)',  text: '#fdba74' },
  'Regulatory':       { bg: 'rgba(168,85,247,0.08)',  border: 'rgba(168,85,247,0.2)',  text: '#d8b4fe' },
  'Founder conflict': { bg: 'rgba(236,72,153,0.08)',  border: 'rgba(236,72,153,0.2)',  text: '#f9a8d4' },
  'Pivot':            { bg: 'rgba(223,225,4,0.06)',   border: 'rgba(223,225,4,0.2)',   text: '#DFE104' },
  'Unknown':          { bg: 'rgba(113,113,122,0.08)', border: 'rgba(113,113,122,0.2)', text: '#a1a1aa' },
}

const CAUSE_EMOJI = {
  'No PMF': '🎯', 'Ran out of money': '💸', 'Competition': '⚔️',
  'Bad timing': '⏰', 'Regulatory': '⚖️', 'Founder conflict': '💔',
  'Pivot': '🔄', 'Unknown': '❓',
}

export default function CompanyDrawer({ company, onClose }) {
  const [reporting, setReporting] = useState(false)
  if (!company) return null

  const causeColor = CAUSE_COLORS[company.cause_of_death] || CAUSE_COLORS['Unknown']

  return (
    <>
      {/* Backdrop */}
      <div
        style={{ position: 'fixed', inset: 0, zIndex: 40, background: 'rgba(0,0,0,0.7)', backdropFilter: 'blur(4px)' }}
        onClick={onClose}
      />

      {/* Panel */}
      <div
        className="drawer open"
        style={{
          position: 'fixed', right: 0, top: 0, bottom: 0, zIndex: 50,
          overflowY: 'auto', width: '440px', maxWidth: '100vw',
          background: '#0D0D10',
          borderLeft: '2px solid #1A1A1D',
          boxShadow: '-24px 0 80px rgba(0,0,0,0.9)',
          fontFamily: '"Space Grotesk", system-ui, sans-serif',
        }}
      >
        {/* ── Header ─────────────────────────────── */}
        <div style={{ borderBottom: '1px solid #1A1A1D', padding: '24px' }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '28px' }}>
            <button
              onClick={onClose}
              style={navBtnStyle}
              onMouseEnter={e => e.currentTarget.style.color = '#FAFAFA'}
              onMouseLeave={e => e.currentTarget.style.color = '#52525B'}
            >
              ← CLOSE
            </button>
            <button
              onClick={() => setReporting(true)}
              style={{
                display: 'flex', alignItems: 'center', gap: '5px',
                color: '#52525B', fontSize: '10px', fontWeight: 700,
                textTransform: 'uppercase', letterSpacing: '0.1em',
                background: 'none', border: '1px solid #27272A',
                borderRadius: 0, cursor: 'pointer', padding: '5px 12px',
                fontFamily: 'inherit', transition: 'color 0.15s, border-color 0.15s',
              }}
              onMouseEnter={e => { e.currentTarget.style.color = '#fca5a5'; e.currentTarget.style.borderColor = 'rgba(239,68,68,0.4)' }}
              onMouseLeave={e => { e.currentTarget.style.color = '#52525B'; e.currentTarget.style.borderColor = '#27272A' }}
            >
              ⚑ REPORT
            </button>
          </div>

          <div style={{ fontSize: '10px', fontWeight: 700, color: '#DFE104', letterSpacing: '0.14em', marginBottom: '10px', textTransform: 'uppercase' }}>
            OBITUARY
          </div>

          <h2 style={{
            fontWeight: 700, textTransform: 'uppercase', letterSpacing: '-0.02em',
            fontSize: 'clamp(1.4rem, 4vw, 2rem)', color: '#FAFAFA',
            lineHeight: 1.05, marginBottom: '10px',
          }}>
            {company.name}
          </h2>

          <div style={{ fontFamily: '"DM Mono", monospace', fontSize: '12px', color: '#52525B', marginBottom: '16px' }}>
            {company.founded || '?'} — {company.died || '?'}
            {company.funding_raised && (
              <span style={{ marginLeft: '12px', color: '#3F3F46' }}>· {company.funding_raised} raised</span>
            )}
          </div>

          {company.epitaph && (
            <div style={{
              fontSize: '13px', fontStyle: 'italic', color: '#71717A',
              lineHeight: 1.6, borderLeft: '2px solid #DFE104', paddingLeft: '12px',
            }}>
              "{company.epitaph}"
            </div>
          )}
        </div>

        {/* ── Body ───────────────────────────────── */}
        <div style={{ padding: '24px', display: 'flex', flexDirection: 'column', gap: '24px' }}>

          {/* Cause of death */}
          <div>
            <SectionLabel>CAUSE OF DEATH</SectionLabel>
            <div style={{
              display: 'flex', alignItems: 'center', gap: '12px',
              background: causeColor.bg,
              border: `1px solid ${causeColor.border}`,
              padding: '14px 16px',
            }}>
              <span style={{ fontSize: '20px' }}>{CAUSE_EMOJI[company.cause_of_death] || '❓'}</span>
              <span style={{ fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.08em', color: causeColor.text, fontSize: '13px' }}>
                {company.cause_of_death}
              </span>
            </div>
          </div>

          {/* Post-mortem */}
          {company.summary && (
            <div>
              <SectionLabel>POST-MORTEM</SectionLabel>
              <p style={{
                fontSize: '14px', color: '#D4D4D8', lineHeight: 1.75,
                background: '#111115', border: '1px solid #1A1A1D',
                padding: '14px 16px', margin: 0,
              }}>
                {company.summary}
              </p>
            </div>
          )}

          {/* Record */}
          <div>
            <SectionLabel>RECORD</SectionLabel>
            <div style={{ background: '#111115', border: '1px solid #1A1A1D', overflow: 'hidden' }}>
              {[
                ['Founded', company.founded || 'Unknown'],
                ['Closed',  company.died    || 'Unknown'],
                ['Funding', company.funding_raised || 'Unknown'],
                ['Source',  SOURCE_DISPLAY[company.source] || company.source],
              ].map(([label, val], i, arr) => (
                <div key={label} style={{
                  display: 'flex', justifyContent: 'space-between', alignItems: 'center',
                  padding: '10px 16px',
                  borderBottom: i < arr.length - 1 ? '1px solid #1A1A1D' : 'none',
                }}>
                  <span style={{ fontSize: '10px', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.12em', color: '#3F3F46' }}>{label}</span>
                  <span style={{ fontFamily: '"DM Mono", monospace', fontSize: '12px', color: '#A1A1AA' }}>{val}</span>
                </div>
              ))}
            </div>
          </div>

          {/* Source link */}
          {company.url && (
            <a
              href={company.url} target="_blank" rel="noopener noreferrer"
              style={{
                display: 'block', textAlign: 'center', padding: '12px',
                border: '1px solid #27272A',
                color: '#52525B', fontSize: '10px', fontWeight: 700,
                textTransform: 'uppercase', letterSpacing: '0.12em',
                textDecoration: 'none', transition: 'border-color 0.15s, color 0.15s',
              }}
              onMouseEnter={e => { e.currentTarget.style.borderColor = '#DFE104'; e.currentTarget.style.color = '#DFE104' }}
              onMouseLeave={e => { e.currentTarget.style.borderColor = '#27272A'; e.currentTarget.style.color = '#52525B' }}
            >
              VIEW SOURCE →
            </a>
          )}
        </div>
      </div>

      {reporting && <ReportModal company={company} onClose={() => setReporting(false)} />}
    </>
  )
}

const SOURCE_DISPLAY = {
  india_db: '🇮🇳 India DB', global_db: '🌍 Global DB',
  inc42: '📰 Inc42', crunchbase: '📊 Crunchbase',
  failory: '💀 Failory', web: '🌐 Web', wikidata: 'Wikipedia',
}

function SectionLabel({ children }) {
  return (
    <div style={{ fontSize: '10px', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.14em', color: '#3F3F46', marginBottom: '10px' }}>
      {children}
    </div>
  )
}

const navBtnStyle = {
  display: 'flex', alignItems: 'center', gap: '6px',
  color: '#52525B', fontSize: '10px', fontWeight: 700,
  textTransform: 'uppercase', letterSpacing: '0.12em',
  background: 'none', border: 'none', cursor: 'pointer',
  padding: 0, transition: 'color 0.15s', fontFamily: 'inherit',
}
