from app.core.security import create_access_token, verify_access_token

token = create_access_token({"sub": "1"})

header, payload, signature = token.split(".")

modified_signature = ("A" if signature[0] != "A" else "B") + signature[1:]

invalid_token = f"{header}.{payload}.{modified_signature}"

payload = verify_access_token(invalid_token)

print(payload)
