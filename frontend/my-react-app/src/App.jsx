import React, { useEffect, useState } from 'react'
import PricingCard from './components/PricingCard'

export default function App() {
  const [pricing, setPricing] = useState(null)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetch('/pricing', { credentials: 'include' }) // keep sticky cookie
      .then((r) => {
        if (!r.ok) throw new Error('Network error')
        return r.json()
      })
      .then((data) => setPricing(data))
      .catch((err) => setError(err.message))
  }, [])

  if (error) return <div className="center">Error: {error}</div>
  if (!pricing) return <div className="center">Loading...</div>

  return (
    <div className="container">
      <header>
        <h1>Pricing — {pricing.version}</h1>
        <p>Served by backend (no frontend toggles).</p>
      </header>

      <div className="grid">
        {pricing.plans.map((plan) => (
          <PricingCard key={plan.name} plan={plan} />
        ))}
      </div>
    </div>
  )
}
