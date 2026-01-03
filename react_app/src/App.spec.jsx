import React from 'react'
import { render, screen } from '@testing-library/react'
import App from './App'

test('renders menu and start button', () => {
  render(<App />)
  expect(screen.getByText(/INICIAR/i)).toBeTruthy()
})
