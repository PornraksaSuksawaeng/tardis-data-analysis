import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df_clean = pd.read_csv("cleaned_dataset.csv", sep=",", encoding="utf-8")
# lines_means = pd.read_csv("historical_means.csv", sep=";", encoding="utf-8")

def filter_df(df, gare_arrivee=None, gare_depart=None):
    if gare_arrivee is not None:
        df = df[df["Gare d'arrivée"] == gare_arrivee]
    if gare_depart is not None:
        df = df[df["Gare de départ"] == gare_depart]
    return df

def total_trips(df):
    return int(df["Nombre de circulations prévues"].sum())

def average_delays(df):
    return round(df["Retard moyen de tous les trains à l'arrivée"].mean(), 2)

def punctuality_rate(df):
    scheduled_trains = df["Nombre de circulations prévues"].sum()
    cancelled_trains = df["Nombre de trains annulés"].sum()
    arrival_delayed_trains = df["Nombre de trains en retard à l'arrivée"].sum()

    on_time_arrivals = scheduled_trains - cancelled_trains - arrival_delayed_trains
    return round((on_time_arrivals / scheduled_trains * 100), 1)

st.set_page_config(
    page_title="Dashboard Stats SNCF",
    page_icon="🚆",
    layout="wide",
)

st.sidebar.header("Filtres")

gare_arrivee = st.sidebar.selectbox(
    "Choisi la gare d'arrivée",
    sorted(df_clean["Gare d'arrivée"].unique()),
    index=None,
    placeholder="Sélectionne une gare"
)

filtered_df = filter_df(df_clean, gare_arrivee)

gare_depart = st.sidebar.selectbox(
    "Choisi la gare de départ",
    sorted(filtered_df["Gare de départ"].unique()),
    index=None,
    placeholder="Sélectionne une gare de départ"
)

filtered_df = filter_df(df_clean, gare_arrivee, gare_depart)

st.sidebar.header("Graphiques")
show_graph1 = st.sidebar.checkbox("Afficher la moyenne des retard", value=True)
show_graph2 = st.sidebar.checkbox("Afficher les causes de retard", value=True)

st.title("Analyse des retards SNCF")

col1, col2 = st.columns(2)

if gare_arrivee is not None:
    col1.markdown(f"### Gare d'arrivée sélectionnée : {gare_arrivee}")
if gare_depart is not None:
    col2.markdown(f"### Gare de départ sélectionnée : {gare_depart}")
if gare_depart is None and gare_arrivee is None:
    st.markdown("### Aucune gare d'arrivée sélectionnée.")

st.divider()

col1, col2, col3 = st.columns(3)

col1.metric("Total des trajets", f"{total_trips(filtered_df):,}".replace(",", " "))
col2.metric("Retard moyen (min)", average_delays(filtered_df))
col3.metric("Taux de ponctualité", f"{punctuality_rate(filtered_df)}%")

st.divider()

if show_graph1:
    st.subheader("Moyenne mensuelle du nombre de trains en retard")

    monthly_delays = filtered_df.groupby("Month")["Nombre de trains en retard à l'arrivée"].mean().reset_index()
    monthly_delays.columns = ["Mois", "Moyenne des trains en retard"]

    monthly_delays["Mois"] = monthly_delays["Mois"].astype(int)
    monthly_delays["Moyenne des trains en retard"] = round(monthly_delays["Moyenne des trains en retard"], 2)

    st.line_chart(monthly_delays, x="Mois", y="Moyenne des trains en retard", color="#8EE9FE")

    st.divider()

if show_graph2:
    st.subheader("Pourcentage moyen de retards selon les différentes causes")

    causes = [
        ["Prct retard pour causes externes", "Externes"],
        ["Prct retard pour cause infrastructure", "Infrastructure"],
        ["Prct retard pour cause gestion trafic", "Gestion trafic"],
        ["Prct retard pour cause matériel roulant", "Matériel roulant"],
        [
            "Prct retard pour cause gestion en gare et réutilisation de matériel",
            "Gestion en gare et réutilisation de matériel",
        ],
        [
            "Prct retard pour cause prise en compte voyageurs (affluence, gestions PSH, correspondances)",
            "Prise en compte voyageurs",
        ],
    ]

    pourcentages = []
    labels = []
    for cause in causes:
        pourcentages.append(round(filtered_df[cause[0]].mean(), 2))
        labels.append(cause[1])
        
    causes_delays = pd.DataFrame(
        {
            "Cause du retard": labels,
            "Pourcentage de trains en retard": pourcentages
        }
    )

    st.bar_chart(causes_delays, x="Cause du retard", y="Pourcentage de trains en retard", color="#8EE9FE",height=500)

    st.divider()

left, center, right = st.columns([1, 4, 1])

exec_modele = False
result = None
month = None

with center:
    st.title("Modèle de prédiction des retards")
    st.write("")

    date = st.date_input("Date de départ", value=None)

    if date is not None:
        month = date.month

    if st.button("Générer la prédiction", type="primary", use_container_width=True):
        if month is not None and gare_arrivee is not None and gare_depart is not None:
            exec_modele = True
        else:
            st.error("Veuillez sélectionner tous les paramètres pour générer la prédiction.")

    if exec_modele:
        with st.spinner("Prédiction en cours ...", show_time=True):
            import time
            time.sleep(3)
            # Ici on va déclancher l'exectution du modèle
            result = 7.21

    if result is not None:
        exec_modele = False
        container = st.container(border=True)
        with container:
            st.markdown("### Résultat de la prédiction")
            st.metric("Retard estimé", f"{result} min")