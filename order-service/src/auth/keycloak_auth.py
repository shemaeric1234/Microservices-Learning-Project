from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from jose import jwt
from django.conf import settings
from django.contrib.auth.models import AnonymousUser

class KeycloakJWTAuthentication(BaseAuthentication):

    def authenticate(self, request):
        auth = request.headers.get("Authorization")

        if not auth or not auth.startswith("Bearer "):
            return None

        token = auth.split(" ")[1]

        try:
            payload = jwt.decode(
                token,
                settings.KEYCLOAK_PUBLIC_KEY,
                algorithms=["RS256"],
                audience=settings.KEYCLOAK_AUDIENCE,
                issuer=settings.KEYCLOAK_ISSUER,
            )
        except Exception:
            raise AuthenticationFailed("Invalid token")

        user = AnonymousUser()
        user.username = payload.get("preferred_username")
        user.roles = payload.get("realm_access", {}).get("roles", [])

        return (user, token)
