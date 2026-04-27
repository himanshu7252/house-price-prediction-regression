# Dashboard Notes

This Next.js dashboard reads from the FastAPI backend.

## Start the dashboard

```bash
cd dashboard
npm install
npm run dev
```

## Start the API first

```bash
uvicorn src.api:app --reload
```

## Environment variable

Create a `.env.local` file inside `dashboard/` and add:

```env
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

