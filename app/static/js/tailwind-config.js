tailwind.config = {
    darkMode: 'class',
    theme: {
        extend: {
            colors: {
                // === SINGLE ACCENT — Azure-Blau (Dynamics 365 connection) ===
                // Ersetzt das 4-Farben-Rainbow-System
                primary: '#3b82f6',     // blue-500 (dark mode accent)
                accent:  '#2563eb',     // blue-600 (light mode accent, mehr Kontrast)
                success: '#22c55e',     // green-500 (nur für Status-Badges)
                warning: '#f59e0b',     // amber-500 (nur für kritische States)

                // === SEMANTISCHE SURFACE-TOKENS (referenzieren CSS-Variablen) ===
                surface: {
                    base:     'var(--surface-base)',
                    raised:   'var(--surface-raised)',
                    elevated: 'var(--surface-elevated)',
                    overlay:  'var(--surface-overlay)',
                },

                // === TEXT-TOKENS ===
                content: {
                    primary:   'var(--text-primary)',
                    secondary: 'var(--text-secondary)',
                    muted:     'var(--text-muted)',
                },

                // === BORDER-TOKENS ===
                edge: {
                    subtle:  'var(--border-subtle)',
                    default: 'var(--border-default)',
                    strong:  'var(--border-strong)',
                },

                // === ACCENT-TINTS ===
                'accent-muted': 'var(--accent-muted)',
                'accent-dim':   'var(--accent-dim)',

                // Legacy (backward compat während Transition)
                background: '#F8F8F8',
                neutral:    '#333333',
                gray:       '#E5E5E5',
            },

            fontFamily: {
                sans: ['Inter', 'system-ui', '-apple-system', 'sans-serif'],
                mono: ['JetBrains Mono', 'ui-monospace', 'SFMono-Regular', 'Menlo', 'monospace'],
            },

            boxShadow: {
                // Engineering-grade shadows — keine farbigen Glows
                'card':       '0 1px 3px rgba(0,0,0,0.12), 0 1px 2px rgba(0,0,0,0.08)',
                'card-hover': '0 4px 8px rgba(0,0,0,0.16), 0 2px 4px rgba(0,0,0,0.10)',
            },

            inset: {
                'custom': '-5px',
            },
        },
    }
};
