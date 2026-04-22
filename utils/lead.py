def capture_lead(name, email):
    with open("leads.txt", "a") as f:
        f.write(f"{name}, {email}\n")

    return "✅ Lead captured successfully!"