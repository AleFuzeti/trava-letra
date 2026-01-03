import React from 'react'
import { render, screen } from '@testing-library/react'
import '@testing-library/jest-dom'
import App from './App'

test('renders app heading', () => {
  render(<App />)
  expect(screen.getByText(/Trava-letra \(React\)/i)).toBeInTheDocument()
})
