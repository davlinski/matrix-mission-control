/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  theme: {
    extend: {
      colors: {
        command: '#050805',
        panel: '#09100d',
        panel2: '#101814',
        line: 'rgba(255, 255, 255, 0.12)',
        angel: '#FFD447',
        matrix: '#4dff88',
        dim: '#8a948e'
      },
      fontFamily: {
        display: ['Arial', 'sans-serif'],
        mono: ['ui-monospace', 'SFMono-Regular', 'Menlo', 'monospace']
      },
      boxShadow: {
        glow: '0 0 32px rgba(77, 255, 136, 0.18)',
        gold: '0 0 30px rgba(255, 212, 71, 0.16)'
      }
    }
  },
  plugins: []
};
