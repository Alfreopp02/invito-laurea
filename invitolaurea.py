import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd

st.set_page_config(page_title="Invito Laurea", page_icon="🎓")

st.title("🎓 Il mio Invito di Laurea!")

# Connessione al tuo Google Sheet (va configurato nei "Secrets" di Streamlit)
conn = st.connection("gsheets", type=GSheetsConnection)

# Form per l'RSVP
st.subheader("💌 Conferma la tua presenza")

with st.form(key="rsvp_form"):
    nome = st.text_input("Il tuo Nome e Cognome:")
    scelta = st.radio("Ci sarai?", ["Sì, ci sono!", "No, purtroppo no"])
    note = st.text("LUOGO E DATA: 12/08/2026, ORE 19:30, Tenuta Oppedisano")
    
    submit_button = st.form_submit_button(label="Invia Risposta")

if submit_button:
    if nome:
        # Crea un piccolo set di dati con la risposta attuale
        nuovo_invitato = pd.DataFrame([{"Nome": nome, "Presenza": scelta, "Note": note}])
        
        # Legge i dati esistenti dal foglio Google
        dati_esistenti = conn.read()
        
        # Rimuove tutte le righe completamente vuote dal foglio esistente
        dati_esistenti = dati_esistenti.dropna(how="all")
        
        # Unisce i vecchi dati con il nuovo invitato
        dati_aggiornati = pd.concat([dati_esistenti, nuovo_invitato], ignore_index=True)
       
        dati_aggiornati = dati_aggiornati.fillna("")  # Riempe i vuoti
        dati_aggiornati = dati_aggiornati.astype(str) # Converte tutto in testo
        dati_aggiornati = dati_aggiornati.replace("nan", "") # Pulisce eventuali residui
        
        # Aggiorna il foglio Google con i dati puliti
        conn.update(data=dati_aggiornati)
        
        st.success(f"Grazie {nome}, la tua risposta è stata salvata!")
        if scelta == "Sì, ci sono!":
            st.balloons()
    else:
        st.error("Per favore, inserisci il tuo nome.")