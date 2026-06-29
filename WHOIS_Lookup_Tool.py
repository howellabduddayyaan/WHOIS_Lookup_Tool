# ==========================
# === WHOIS Lookup Tool ====
# ==========================

import whois

def clean(value):
    if isinstance(value, list):
        value = value[0]
        
    if hasattr(value, "strftime"):
        return value.strftime("%d %B %Y")
    
    return value

print("\n=== WHOIS Lookup Tool ===\n")

domain = input("Enter a domain (e.g. tryhackme.com): ")

# _________________________________________________________________________________________________

try:

    info = whois.whois(domain)

    print("\n=== Information ===\n")

    print("Domain Name :", clean(info.domain_name))
    print("Registrar   :", clean(info.registrar))
    print("Created     :", clean(info.creation_date))
    print("Expires     :", clean(info.expiration_date))
    print("Name Servers:", clean(info.name_servers))
    print("Status      :", clean(info.status))

except Exception as e:
    print("\nLookup failed.")
    print(e)
    
# _________________________________________________________________________________________________