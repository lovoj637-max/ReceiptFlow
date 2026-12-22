# ReceiptFlow

ReceiptFlow is a FastAPI application for uploading receipt images and extracting
text, totals, and dates with Tesseract OCR.
It helps freelancers and small teams spot missing receipt details before
exporting tax-year expenses. The interface is available in English and Spanish.

## Deploy on Render

1. Push this repository to GitHub.
2. In Render, create a Blueprint from the repository and apply `render.yaml`.
3. Wait for the API service and PostgreSQL database to finish deploying.

The Blueprint builds the API with Docker, including the Tesseract OCR executable,
and configures the health check, generated `SECRET_KEY`, PostgreSQL connection,
and a persistent disk mounted at `/var/data` for uploaded receipts. The service
plan must support persistent disks.

- Set `APP_BASE_URL` to the public HTTPS address of the deployed app.
- Email verification is disabled by default, so new accounts can sign in
  without SMTP setup. To require verification when the app is ready for real
  users, set `REQUIRE_EMAIL_VERIFICATION=true` and configure `SMTP_HOST`,
  `SMTP_USERNAME`, `SMTP_PASSWORD`, and `SMTP_FROM_EMAIL` on the Render service.
  The sender address must be authorized by the email provider. Email uses
  STARTTLS on port 587 by default; for an SSL-only SMTP provider, also set
  `SMTP_PORT=465` and `SMTP_USE_SSL=true`. Verification links expire after 24
  hours, and users can request another from the sign-in form.

- API health check: `/health`
- API documentation: `/docs`
- Web app: `/`

## Run locally

Install the requirements and Tesseract OCR, then set a `SECRET_KEY` and run:

```powershell
pip install -r requirements.txt
$env:SECRET_KEY = "use-a-local-development-secret"
uvicorn main:app --reload
```

The app uses `tracker.db` locally unless `DATABASE_URL` is set. Set
`TESSERACT_CMD` if the Tesseract executable is not on `PATH`.
Sign-in tokens are stored in the browser and expire after seven days.

Receipt uploads are deduplicated per account by exact image content. Uploading
the same image again returns the existing receipt; a cropped or re-encoded
image is treated as a separate upload.

Free accounts can store up to five unique receipts. Active or trialing Pro
subscriptions remove the upload limit.

## Tax organizer

Review each receipt to edit its merchant, date, expense category, and business
purpose. Export a tax-year CSV from the app or call
`GET /api/v1/receipts/export.csv?tax_year=YYYY`. Receipts with missing or
unrecognized dates are included and flagged for review rather than assigned to
a tax year. Add expenses without a receipt in the dashboard; manual entries can
also be edited or deleted and are included in the tax-year CSV. The
authenticated expense API is available at `GET` and `POST /api/v1/expenses`,
with `PATCH` and `DELETE /api/v1/expenses/{id}` for changes. Categories are for
organizing records; users should verify tax treatment with a qualified tax
professional.

### Stripe subscriptions

1. In Stripe, create the Pro product and a recurring USD $5/month Price.
2. Add `STRIPE_SECRET_KEY`, `STRIPE_PRICE_ID`, and `APP_BASE_URL` to the API
   service variables. `APP_BASE_URL` must be the public HTTPS URL of the app.
3. Add a Stripe webhook endpoint at
   `https://YOUR_APP_HOST/api/v1/stripe/webhook` and subscribe it to
   `checkout.session.completed`, `customer.subscription.created`,
   `customer.subscription.updated`, and `customer.subscription.deleted`.
4. Copy that webhook's signing secret into the `STRIPE_WEBHOOK_SECRET` Render
   variable. Enable the Stripe customer portal if users should manage or cancel
   their subscriptions.

Test with Stripe test-mode keys and a test Price before switching to live mode.
Never commit Stripe secrets or put them in browser code. Pro access is changed
only by verified Stripe subscription webhooks.

Authenticated users can create a recurring price from
`POST /api/v1/prices` with a JSON body such as:

```json
{
  "amount": 5,
  "currency": "usd",
  "interval": "month",
  "product_id": null
}
```

Set `STRIPE_PRODUCT_ID` to reuse an existing Stripe Product. If it is omitted,
the endpoint creates the price as a ReceiptFlow Pro product price. The
`amount` field is in dollars and other major currency units.
