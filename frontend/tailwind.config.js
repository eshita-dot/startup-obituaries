/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      fontFamily: {
        sans: ['"Space Grotesk"', 'system-ui', 'sans-serif'],
        mono: ['"DM Mono"', 'monospace'],
      },
      colors: {
        accent: '#DFE104',
        'accent-fg': '#000000',
        surface: '#09090B',
        fg: '#FAFAFA',
        muted: '#27272A',
        'muted-fg': '#A1A1AA',
        border: '#3F3F46',
      },
    },
  },
  plugins: [],
}
