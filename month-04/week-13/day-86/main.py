from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()


password = "MyRecommendedPassword123"

hashed_password = password_hash.hash(password)

print(hashed_password)  # password hashed string


is_valid = password_hash.verify(
    "MyRecommendedPassword012", hashed_password
)  # verify storaged hashed_password match with latest input password

print(is_valid)
