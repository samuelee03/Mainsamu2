import json

# 1. Carichiamo i dati
with open("Mainsamu2\\modulo_3.json", "r", encoding="utf-8") as file: 
    contenuto = json.load(file)

# 2. Accediamo alla lista dentro la chiave "dati"
clienti = contenuto["dati"] 

# 3. Ordiniamo
# reverse=True mette la priorità 5 per prima. 
# Se vuoi la priorità 1 per prima, togli "reverse=True" o cambia la logica.
clienti_ordinati = sorted(clienti, key=lambda x: (x["priorita"], x["patrimonio"]), reverse=True) 

# 4. Salvataggio su file (opzionale, se ti serve ancora)
with open("clienti_ordinati.json", "w", encoding="utf-8") as file_out: 
    json.dump(clienti_ordinati, file_out, indent=2, ensure_ascii=False)

# 5. STAMPA A VIDEO (La parte che ti manca)
print(f"{'NOME':<15} {'COGNOME':<15} {'PRIORITÀ':<10} {'PATRIMONIO':<15}")
print("-" * 55)

for c in clienti_ordinati:
    # Usiamo f-string per incolonnare bene i dati
    print(f"{c['nome']:<15} {c['cognome']:<15} {c['priorita']:<10} {c['patrimonio']:<15,.2f}€")

print("\nLista ordinata creata e stampata con successo!")





   
  

