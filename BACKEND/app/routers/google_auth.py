import secrets
from urllib.parse import urlencode

import httpx
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.config import settings
from app.database import get_db
from app.models.user import User
from app.security import create_access_token, hash_password

router = APIRouter(prefix="/api/auth/google", tags=["auth"])

GOOGLE_AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
GOOGLE_TOKEN_URL = "https://oauth2.googleapis.com/token"
GOOGLE_USERINFO_URL = "https://www.googleapis.com/oauth2/v3/userinfo"


@router.get("/login")
def google_login():
    """Kicks off the OAuth authorization-code flow by redirecting to Google's
    consent screen. Requires GOOGLE_CLIENT_ID/SECRET to be set in .env -- see
    README for how to obtain them from Google Cloud Console."""
    if not settings.google_client_id:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Google OAuth belum dikonfigurasi. Set GOOGLE_CLIENT_ID/GOOGLE_CLIENT_SECRET di .env.",
        )

    params = {
        "client_id": settings.google_client_id,
        "redirect_uri": settings.google_redirect_uri,
        "response_type": "code",
        "scope": "openid email profile",
        "access_type": "online",
        "prompt": "select_account",
    }
    return RedirectResponse(f"{GOOGLE_AUTH_URL}?{urlencode(params)}")


@router.get("/callback")
def google_callback(
    code: str | None = None,
    error: str | None = None,
    db: Session = Depends(get_db),
):
    """Google redirects here with an authorization code. We exchange it for
    Google's access token, fetch the profile, upsert a local User (linked by
    google_id, falling back to matching an existing email/password account),
    issue our own JWT, then hand off to the frontend via a redirect carrying
    the token in the query string (the frontend picks it up and completes
    the login client-side -- see /login/google-callback)."""
    if error or not code:
        return RedirectResponse(f"{settings.frontend_url}/login?google_error=1")

    try:
        with httpx.Client(timeout=10) as client:
            token_res = client.post(
                GOOGLE_TOKEN_URL,
                data={
                    "code": code,
                    "client_id": settings.google_client_id,
                    "client_secret": settings.google_client_secret,
                    "redirect_uri": settings.google_redirect_uri,
                    "grant_type": "authorization_code",
                },
            )
            token_res.raise_for_status()
            google_access_token = token_res.json()["access_token"]

            userinfo_res = client.get(
                GOOGLE_USERINFO_URL,
                headers={"Authorization": f"Bearer {google_access_token}"},
            )
            userinfo_res.raise_for_status()
            profile = userinfo_res.json()
    except httpx.HTTPError:
        return RedirectResponse(f"{settings.frontend_url}/login?google_error=1")

    google_id = profile.get("sub")
    email = profile.get("email")
    full_name = profile.get("name") or email

    if not google_id or not email:
        return RedirectResponse(f"{settings.frontend_url}/login?google_error=1")

    user = db.query(User).filter(User.google_id == google_id).first()
    if not user:
        # Link to an existing password account with the same email, if any.
        user = db.query(User).filter(User.email == email).first()

    if not user:
        user = User(
            email=email,
            full_name=full_name,
            # Google-linked accounts never log in with a password -- this is
            # an unguessable, unused placeholder, not a real credential.
            hashed_password=hash_password(secrets.token_urlsafe(32)),
            google_id=google_id,
        )
        db.add(user)
    elif not user.google_id:
        user.google_id = google_id

    db.commit()
    db.refresh(user)

    jwt_token = create_access_token(subject=user.email)
    return RedirectResponse(f"{settings.frontend_url}/login/google-callback?token={jwt_token}")
