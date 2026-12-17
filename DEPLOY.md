# Deploy to Render (free)

The site runs on Render as a free web service. The database is on Neon and
uploaded files are on Cloudinary. Both have free plans.

## Keys to create first

| Setting | Where to get it |
| --- | --- |
| `DATABASE_URL` | Neon: create a project, open **Connect**, copy the full connection string (it starts with `postgresql://` and must end with `?sslmode=require`). |
| `CLOUDINARY_URL` | Cloudinary: open the dashboard and copy the **API environment variable** (it starts with `cloudinary://`). |
| `ADMIN_PASSWORD` | Choose a strong password for the `/cms/` login. |

Render creates `DJANGO_SECRET_KEY` for you. Other values come from `render.yaml`.

## Steps

1. Sign in at Render with GitHub.
2. Click **New** > **Blueprint** and pick the `education-updates-django` repo.
3. Render reads `render.yaml`. Fill in the three values above when it asks.
4. Click **Apply**. Render runs `build.sh`, which installs packages, collects
   static files, runs migrations and loads the sample content.
5. Open the `https://<service-name>.onrender.com` address when the deploy ends.

## Notes

- The free web service sleeps after 15 minutes without visitors. The first
  visit after that takes about one minute.
- A free Neon database keeps your data. Render's own free Postgres expires
  after 30 days, so do not use it.
- To use your own domain, add `DJANGO_ALLOWED_HOSTS=yourdomain.com` in Render
  and `DJANGO_CSRF_TRUSTED_ORIGINS=https://yourdomain.com`.
