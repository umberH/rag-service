┌─────────── builder stage ───────────┐
│ python + gcc + uv + dev headers     │
│ → installs everything               │
│ → produces /app/.venv               │
└──────────────┬──────────────────────┘
               │ COPY --from=builder /app/.venv
               ▼
┌─────────── runtime stage ───────────┐
│ python only                         │
│ + the .venv copied from above       │
│ → no gcc, no uv, no caches          │
└─────────────────────────────────────┘