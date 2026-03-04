import { BrowserRouter, Routes, Route } from 'react-router-dom'
import UserLog from './pages/UserLog/UserLog'

export default function App() {
  return (
    <>
      <BrowserRouter>
        <Routes>
          <Route
            path="/"
            element={<UserLog />}
          />
        </Routes>
      </BrowserRouter>
    </>
  )
}