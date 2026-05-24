import { useState } from 'react'

const EXAMPLES = ['food delivery', 'crypto wallet', 'edtech platform', 'on-demand laundry', 'social app for pets']

export default function SearchBar({ onSearch, loading }) {
  const [value, setValue] = useState('')

  function handleSubmit(e) {
    e.preventDefault()
    if (value.trim()) onSearch(value.trim())
  }

  const canSearch = !loading && value.trim()

  return (
    <div style={{ paddingTop: '24px', paddingBottom: '8px' }}>
      {/* ── Input row ──────────────────────────────── */}
      <form onSubmit={handleSubmit} className="search-form">
        <input
          value={value}
          onChange={e => setValue(e.target.value)}
          disabled={loading}
          placeholder={loading ? 'SEARCHING…' : 'ENTER AN IDEA…'}
          autoComplete="off"
          className="search-input"
          style={{
            flex: 1,
            background: 'transparent',
            border: 'none',
            outline: 'none',
            color: '#FAFAFA',
            fontFamily: 'inherit',
            fontWeight: 700,
            textTransform: 'uppercase',
            letterSpacing: '-0.02em',
            fontSize: 'clamp(1.4rem, 4vw, 2.5rem)',
            paddingTop: '16px',
            paddingBottom: '16px',
            paddingRight: '16px',
            caretColor: '#DFE104',
          }}
        />
        <button
          type="submit"
          disabled={!canSearch}
          style={{
            background: canSearch ? '#DFE104' : '#1A1A1D',
            color: canSearch ? '#000' : '#3F3F46',
            border: 'none',
            borderLeft: '2px solid #27272A',
            fontFamily: 'inherit',
            fontWeight: 700,
            fontSize: '11px',
            textTransform: 'uppercase',
            letterSpacing: '0.12em',
            padding: '0 28px',
            cursor: canSearch ? 'pointer' : 'not-allowed',
            transition: 'background 0.2s, color 0.2s',
            whiteSpace: 'nowrap',
            borderRadius: 0,
          }}
        >
          {loading ? '…' : 'SEARCH →'}
        </button>
      </form>

      {/* ── Example suggestions ────────────────────── */}
      <div style={{ marginTop: '14px', display: 'flex', flexWrap: 'wrap', gap: '8px', alignItems: 'center' }}>
        <span style={{
          fontSize: '10px', fontWeight: 700, textTransform: 'uppercase',
          letterSpacing: '0.14em', color: '#3F3F46',
        }}>
          TRY:
        </span>
        {EXAMPLES.map(ex => (
          <button
            key={ex}
            onClick={() => { setValue(ex); onSearch(ex) }}
            disabled={loading}
            style={{
              fontSize: '10px', fontWeight: 700, textTransform: 'uppercase',
              letterSpacing: '0.1em', color: '#52525B',
              background: 'transparent',
              border: '1px solid #27272A',
              borderRadius: 0,
              padding: '4px 12px',
              cursor: loading ? 'not-allowed' : 'pointer',
              fontFamily: 'inherit',
              transition: 'color 0.15s, border-color 0.15s',
            }}
            onMouseEnter={e => {
              if (!loading) {
                e.currentTarget.style.color = '#DFE104'
                e.currentTarget.style.borderColor = '#DFE104'
              }
            }}
            onMouseLeave={e => {
              e.currentTarget.style.color = '#52525B'
              e.currentTarget.style.borderColor = '#27272A'
            }}
          >
            {ex}
          </button>
        ))}
      </div>
    </div>
  )
}
