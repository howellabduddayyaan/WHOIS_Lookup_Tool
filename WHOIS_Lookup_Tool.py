# ==========================
# === WHOIS Lookup Tool ====
# ==========================

import whois

def clean(value):
    if isinstance(value, list):
        return value[0]
    return value

print("\n=== WHOIS Lookup Tool ===\n")

domain = input("Enter a domain (e.g. google.com): ")

# _________________________________________________________________________________________________

try:

    info = whois.whois(domain)

    print("\n=== Information ===\n")

    print("Domain Name :", info.domain_name)
    print("Registrar   :", info.registrar)
    print("Created     :", info.creation_date)
    print("Expires     :", info.expiration_date)
    print("Name Servers:", info.name_servers)
    print("Status      :", info.status)

except Exception as e:
    print("\nLookup failed.")
    print(e)
    
# _________________________________________________________________________________________________