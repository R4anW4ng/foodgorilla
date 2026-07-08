import { useEffect, useState } from 'react'

/**
 * Root component. Each member builds their feature as a component under
 * src/features/<feature-name>/ on their own feature branch:
 *
 *   Member 1  src/features/profile/        (Story 1, 7)
 *   Member 2  src/features/menu/           (Story 2, 9)
 *   Member 3  src/features/meal-builder/   (Story 3, 10)
 *   Member 4  src/features/dashboard/      (Story 4, 11)
 *   Member 5  src/features/vendor/         (Story 5, 8)
 *   Member 6  src/features/subscriptions/  (Story 6)
 */
export default function App() {
  const [apiStatus, setApiStatus] = useState('checking...')

  useEffect(() => {
    fetch('/api/health')
      .then((res) => res.json())
      .then((data) => setApiStatus(data.status))
      .catch(() => setApiStatus('unreachable'))
  }, [])

  return (
    <main style={{ fontFamily: 'system-ui', padding: '2rem' }}>
      <h1>🦍 FoodGorilla</h1>
      <p>Macro-tracked food ordering — three-tier scaffold is running.</p>
      <p>
        Backend API health: <strong>{apiStatus}</strong>
      </p>
    </main>
  )
}
