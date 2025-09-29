import React from 'react'

export default function PricingCard({ plan }) {
  return (
    <div className="card">
      <h3>{plan.name}</h3>
      <div className="price">{plan.currency} {plan.price}</div>
      <ul>
        {plan.features.map((f, i) => <li key={i}>{f}</li>)}
      </ul>
      <button className="btn">Choose</button>
    </div>
  )
}
