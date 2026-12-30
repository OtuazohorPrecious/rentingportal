import { useEffect, useState } from 'react'

const API_URL = window.API_URL ?? import.meta.env.VITE_API_URL
const naira = (amount) => '₦' + amount.toLocaleString('en-NG')

export default function App() {
  const [area, setArea] = useState('')
  const [maxRent, setMaxRent] = useState('')
  const [filters, setFilters] = useState({})
  const [homes, setHomes] = useState([])
  const [status, setStatus] = useState('loading')

  useEffect(() => {
    fetch(`${API_URL}/listings?${new URLSearchParams(filters)}`)
      .then((response) => {
        if (!response.ok) throw new Error(`API answered ${response.status}`)
        return response.json()
      })
      .then((data) => {
        setHomes(data)
        setStatus('ready')
      })
      .catch((error) => {
        console.error(error)
        setStatus('error')
      })
  }, [filters])

  function search(event) {
    event.preventDefault()
    setStatus('loading')
    const next = {}
    if (area) next.area = area
    if (maxRent) next.max_rent = maxRent
    setFilters(next)
  }

  return (
    <main>
      <h1>Rent straight from the landlord</h1>
      <form onSubmit={search}>
        <label>
          Area
          <input value={area} onChange={(e) => setArea(e.target.value)} placeholder="Yaba" />
        </label>
        <label>
          Highest rent for one year (₦)
          <input type="number" value={maxRent} onChange={(e) => setMaxRent(e.target.value)} />
        </label>
        <button>Search</button>
      </form>

      {status === 'loading' && <p>Loading homes…</p>}
      {status === 'error' && <p>We could not load homes. Try again.</p>}
      {status === 'ready' && homes.length === 0 && <p>No homes match. Try a higher rent.</p>}
      {status === 'ready' &&
        homes.map((home) => (
          <article key={home.id}>
            <h2>{naira(home.rent_per_year)} a year</h2>
            <p>
              {home.bedrooms} bedroom, {home.area}, {home.landmark}
            </p>
            <p>To move in: {naira(home.rent_per_year + home.other_fees)}</p>
            <p>{home.description}</p>
          </article>
        ))}
    </main>
  )
}