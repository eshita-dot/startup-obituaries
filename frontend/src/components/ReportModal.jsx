import { useState } from 'react'
import { reportCompany } from '../api'

const ISSUES = [
  'Company is not actually dead',
  'Wrong cause of death',
  'Wrong founding / closing year',
  'Wrong funding amount',
  'Duplicate entry',
  'Company is unrelated to search',
  'Other',
]

export default function ReportModal({ company, onClose }) {
  const [issue, setIssue]           = useState('')
  const [correctInfo, setCorrectInfo] = useState('')
  const [status, setStatus]         = useState('idle')

  async function handleSubmit(e) {
    e.preventDefault()
    if (!issue) return
    setStatus('submitting')
    try {
      await reportCompany({ company_name: company.name, source: company.source, issue, correct_info: correctInfo })
      setStatus('done')
    } catch {
      setStatus('error')
    }
  }

  return (
    <>
      {/* Backdrop */}
      <div
        onClick={onClose}
        style={{ position: 'fixed', inset: 0, zIndex: 60, background: 'rgba(0,0,0,0.8)', backdropFilter: 'blur(4px)' }}
      />

      {/* Modal */}
      <div style={{
        position: 'fixed', zIndex: 70,
        top: '50%', left: '50%',
        transform: 'translate(-50%, -50%)',
        width: '440px', maxWidth: 'calc(100vw - 32px)',
        background: '#0D0D10',
        border: '2px solid #27272A',
        padding: '28px',
        fontFamily: '"Space Grotesk", system-ui, sans-serif',
        boxShadow: '0 32px 80px rgba(0,0,0,0.9)',
      }}>
        {status === 'done' ? (
          <div style={{ textAlign: 'center', padding: '16px 0' }}>
            <div style={{ fontSize: '28px', marginBottom: '12px', color: '#DFE104' }}>✓</div>
            <p style={{ color: '#FAFAFA', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.08em', fontSize: '13px', marginBottom: '6px' }}>
              Report submitted
            </p>
            <p style={{ color: '#71717A', fontSize: '13px', marginBottom: '24px', lineHeight: 1.6 }}>
              Thanks — we'll review and correct it.
            </p>
            <button onClick={onClose} style={btnStyle('#27272A', '#A1A1AA')}>CLOSE</button>
          </div>
        ) : (
          <form onSubmit={handleSubmit}>
            <div style={{ marginBottom: '20px' }}>
              <div style={{ fontSize: '10px', fontWeight: 700, color: '#DFE104', letterSpacing: '0.14em', textTransform: 'uppercase', marginBottom: '6px' }}>
                REPORT INCORRECT DATA
              </div>
              <div style={{ fontSize: '18px', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '-0.02em', color: '#FAFAFA' }}>
                {company.name}
              </div>
            </div>

            <div style={{ marginBottom: '16px' }}>
              <label style={labelStyle}>WHAT'S WRONG?</label>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '6px' }}>
                {ISSUES.map(opt => (
                  <label key={opt} style={{
                    display: 'flex', alignItems: 'center', gap: '10px',
                    cursor: 'pointer', padding: '8px 12px',
                    fontSize: '13px',
                    background: issue === opt ? 'rgba(223,225,4,0.08)' : 'transparent',
                    border: `1px solid ${issue === opt ? 'rgba(223,225,4,0.3)' : '#27272A'}`,
                    color: issue === opt ? '#DFE104' : '#A1A1AA',
                    transition: 'all 0.15s',
                  }}>
                    <input
                      type="radio" name="issue" value={opt}
                      checked={issue === opt}
                      onChange={() => setIssue(opt)}
                      style={{ accentColor: '#DFE104' }}
                    />
                    {opt}
                  </label>
                ))}
              </div>
            </div>

            <div style={{ marginBottom: '20px' }}>
              <label style={labelStyle}>CORRECT INFORMATION (OPTIONAL)</label>
              <textarea
                value={correctInfo}
                onChange={e => setCorrectInfo(e.target.value)}
                placeholder="e.g. The company actually closed in 2022, not 2020."
                rows={3}
                style={{
                  width: '100%', background: '#111115', border: '1px solid #27272A',
                  borderRadius: 0, color: '#FAFAFA', fontSize: '13px',
                  padding: '10px 12px', fontFamily: 'inherit',
                  resize: 'vertical', outline: 'none',
                  transition: 'border-color 0.15s',
                }}
                onFocus={e => e.currentTarget.style.borderColor = '#DFE104'}
                onBlur={e => e.currentTarget.style.borderColor = '#27272A'}
              />
            </div>

            {status === 'error' && (
              <p style={{ color: '#fca5a5', fontSize: '12px', marginBottom: '12px', textTransform: 'uppercase', letterSpacing: '0.08em', fontWeight: 700 }}>
                Failed to submit. Please try again.
              </p>
            )}

            <div style={{ display: 'flex', gap: '8px' }}>
              <button type="button" onClick={onClose} style={btnStyle('#1A1A1D', '#52525B')}>
                CANCEL
              </button>
              <button
                type="submit"
                disabled={!issue || status === 'submitting'}
                style={btnStyle(
                  !issue || status === 'submitting' ? '#1A1A1D' : '#DFE104',
                  !issue || status === 'submitting' ? '#3F3F46' : '#000',
                  true,
                )}
              >
                {status === 'submitting' ? 'SUBMITTING…' : 'SUBMIT REPORT'}
              </button>
            </div>
          </form>
        )}
      </div>
    </>
  )
}

const labelStyle = {
  display: 'block', fontSize: '10px', fontWeight: 700,
  color: '#3F3F46', letterSpacing: '0.14em', textTransform: 'uppercase',
  marginBottom: '8px',
}

function btnStyle(bg, color, flex = false) {
  return {
    flex: flex ? 1 : undefined,
    padding: '10px 16px', background: bg, color,
    border: 'none', borderRadius: 0, cursor: 'pointer',
    fontFamily: 'inherit', fontWeight: 700, fontSize: '11px',
    textTransform: 'uppercase', letterSpacing: '0.1em',
    transition: 'background 0.15s',
  }
}
