import csv

utenti = []

with open('utenti.csv', newline="") as f:
    lettore = csv.DictReader(f)
    for riga in lettore:
        utenti.append({
            "nome": riga["nome"],
            "eta": int(riga["eta"]),
            "attivo": riga["attivo"] == "True"
        })

attivi = [u for u in utenti if u["attivo"]]
totale_attivi = len(attivi)
media_eta = sum(u["eta"] for u in attivi)/ totale_attivi

with open("utenti_out.csv", "w", newline="") as f:
    campi=["nome", "eta"]
    writer = csv.DictWriter(f, fieldnames=campi)
    writer.writeheader
    for u in attivi:
        writer.writerow({"nome": u["nome"], "eta": u["eta"]})

print(f"Totale utenti attivi: {totale_attivi}")
print(f"Media età utenti attivi: {media_eta:.1f}")
print("Report CSV generato: report.csv")