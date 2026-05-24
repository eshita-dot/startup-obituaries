// In dev, BASE is '' and Vite's proxy forwards /api → localhost:8000.
// In production, set VITE_API_URL=https://your-app.railway.app in Vercel env vars.
const BASE = (import.meta.env.VITE_API_URL ?? '').replace(/\/$/, '')

export async function searchIdea(idea) {
  const resp = await fetch(`${BASE}/api/search`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ idea }),
  })
  if (!resp.ok) {
    const err = await resp.json().catch(() => ({}))
    throw new Error(err.detail || `Server error ${resp.status}`)
  }
  return resp.json()
}

export async function reportCompany({ company_name, source, issue, correct_info = '' }) {
  const resp = await fetch(`${BASE}/api/report`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ company_name, source, issue, correct_info }),
  })
  if (!resp.ok) throw new Error('Failed to submit report')
  return resp.json()
}
