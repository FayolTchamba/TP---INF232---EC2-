import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os
from datetime import datetime
import json

# ─── Configuration de la page ───────────────────────────────────────────────
st.set_page_config(
    page_title="CampusVoix",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── CSS personnalisé ────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap');

:root {
    --green:  #00C853;
    --red:    #FF3D00;
    --yellow: #FFD600;
    --dark:   #0A0A0F;
    --card:   #12121A;
    --border: #1E1E2E;
    --text:   #E8E8F0;
    --muted:  #6B6B8A;
}

html, body, [class*="css"] {
    font-family: 'Sora', sans-serif;
    background-color: var(--dark);
    color: var(--text);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: var(--card);
    border-right: 1px solid var(--border);
}

/* Titres */
h1 { font-size: 2.4rem !important; font-weight: 800 !important; letter-spacing: -1px; }
h2 { font-size: 1.5rem !important; font-weight: 700 !important; }
h3 { font-size: 1.1rem !important; font-weight: 600 !important; }

/* Métriques */
[data-testid="metric-container"] {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 16px;
}

/* Bouton principal */
.stButton > button {
    background: linear-gradient(135deg, var(--green), #00897B) !important;
    color: #000 !important;
    font-weight: 700 !important;
    font-family: 'Sora', sans-serif !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 10px 28px !important;
    font-size: 1rem !important;
    transition: all 0.2s ease !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 24px rgba(0,200,83,0.3) !important;
}

/* Inputs */
.stTextInput > div > div > input,
.stSelectbox > div > div,
.stTextArea textarea,
.stNumberInput input {
    background: var(--card) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    border-radius: 8px !important;
    font-family: 'Sora', sans-serif !important;
}

/* Radio */
.stRadio > div { gap: 8px; }

/* Divider */
hr { border-color: var(--border) !important; }

/* Success / Error */
.stSuccess { background: rgba(0,200,83,0.12) !important; border: 1px solid var(--green) !important; border-radius: 8px !important; }
.stError   { background: rgba(255,61,0,0.12)  !important; border: 1px solid var(--red)   !important; border-radius: 8px !important; }

/* Badge */
.badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 99px;
    font-size: 0.72rem;
    font-weight: 600;
    font-family: 'JetBrains Mono', monospace;
}
.badge-green  { background: rgba(0,200,83,0.15);  color: var(--green);  }
.badge-yellow { background: rgba(255,214,0,0.15); color: var(--yellow); }
.badge-red    { background: rgba(255,61,0,0.15);  color: var(--red);    }

/* Hero banner */
.hero {
    background: linear-gradient(135deg, #0D1B2A 0%, #12121A 60%, #0A1628 100%);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 36px 40px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -40px; right: -40px;
    width: 200px; height: 200px;
    background: radial-gradient(circle, rgba(0,200,83,0.12) 0%, transparent 70%);
    border-radius: 50%;
}

/* Carte section */
.section-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 24px;
    margin-bottom: 20px;
}

/* Tabs */
.stTabs [data-baseweb="tab"] {
    font-family: 'Sora', sans-serif !important;
    font-weight: 600 !important;
}


/* ══ PAGE EXPORT : BLEU FONCÉ + ORANGE ══ */

/* Fond bleu foncé sur toute la zone principale */
.main .block-container {
    background: linear-gradient(160deg, #020818 0%, #0A1628 50%, #050D20 100%) !important;
    border-radius: 16px !important;
}

/* Tableaux : fond bleu foncé, en-têtes orange */
[data-testid="stDataFrame"],
[data-testid="stDataFrame"] > div,
[data-testid="stDataFrame"] iframe {
    background: #020C1E !important;
    border: 1px solid #FF8C00 !important;
    border-radius: 10px !important;
}
[data-testid="stDataFrame"] th,
[data-testid="stDataFrame"] [role="columnheader"] {
    background: linear-gradient(90deg, #FF8C00, #E65C00) !important;
    color: #000000 !important;
    font-weight: 800 !important;
}
[data-testid="stDataFrame"] td,
[data-testid="stDataFrame"] [role="gridcell"] {
    background: #020C1E !important;
    color: #B8D4FF !important;
}
[data-testid="stDataFrame"] tr:nth-child(even) td {
    background: #061428 !important;
}
[data-testid="stDataFrame"] tr:hover td {
    background: #0D2040 !important;
    color: #FF8C00 !important;
}
[data-testid="stDataFrame"] ::-webkit-scrollbar { height: 5px; width: 5px; }
[data-testid="stDataFrame"] ::-webkit-scrollbar-track { background: #020818; }
[data-testid="stDataFrame"] ::-webkit-scrollbar-thumb { background: #FF8C00; border-radius: 3px; }

/* Bouton téléchargement orange */
[data-testid="stDownloadButton"] > button {
    background: linear-gradient(135deg, #FF8C00, #E65C00) !important;
    color: #000000 !important;
    font-weight: 800 !important;
    border: none !important;
    border-radius: 8px !important;
    box-shadow: 0 4px 20px rgba(255,140,0,0.5) !important;
}
[data-testid="stDownloadButton"] > button:hover {
    box-shadow: 0 8px 30px rgba(255,140,0,0.7) !important;
    transform: translateY(-2px) !important;
}
</style>
""", unsafe_allow_html=True)

# ─── Fichier de stockage ─────────────────────────────────────────────────────
DATA_FILE = "reponses.csv"

COLONNES = [
    "timestamp", "nom", "age", "genre", "filiere", "niveau",
    "acces_internet", "type_connexion", "heures_etude_jour",
    "transport", "duree_trajet", "satisfaction_cours",
    "satisfaction_infra", "difficulte_principale",
    "emploi_etudiant", "bourse", "logement",
    "outil_numerique_prefere", "suggestion"
]

def charger_donnees():
    if os.path.exists(DATA_FILE):
        try:
            df = pd.read_csv(DATA_FILE)
            for col in COLONNES:
                if col not in df.columns:
                    df[col] = None
            return df
        except Exception:
            pass
    return pd.DataFrame(columns=COLONNES)

def sauvegarder_reponse(data: dict):
    df = charger_donnees()
    new_row = pd.DataFrame([data])
    df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)

# ─── Sidebar navigation ──────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("<p style='color:#FFFFFF; font-size:1.5rem; font-weight:800; margin-bottom:0;'>🎓 CampusVoix</p>", unsafe_allow_html=True)
    st.markdown("<span class='badge badge-green'>• LIVE</span>", unsafe_allow_html=True)
    st.markdown("---")
    page = st.radio(
        "Navigation",
        ["🗒️ Remplir le formulaire", "📊 Tableau de bord", "📥 Exporter les données"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    df_total = charger_donnees()
    st.metric("Réponses collectées", len(df_total))
    st.markdown(f"<p style='font-size:0.75rem;color:var(--muted)'>Dernière mise à jour<br>{datetime.now().strftime('%d/%m/%Y %H:%M')}</p>", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 1 : FORMULAIRE
# ═══════════════════════════════════════════════════════════════════════════════
if page == "🗒️ Remplir le formulaire":

    st.markdown("""
    <div class='hero'>
        <p style='color:#FFFFFF; font-size:2.4rem; font-weight:800; margin-bottom:10px;'>🗒️ Sondage Étudiant</p>
        <p style='font-size:1.05rem; color:#9090B0; margin:0; max-width:560px;'>
            Cette enquête mesure les <strong style='color:#E8E8F0'>conditions d'études</strong> des étudiants
            de l'Université de Yaoundé 1. Vos réponses sont <strong style='color:#00C853'>anonymes</strong>
            et contribuent à améliorer la qualité de l'enseignement.
        </p>
    </div>
    """, unsafe_allow_html=True)

    with st.form("formulaire_etudiant", clear_on_submit=True):

        # ── Section 1 : Profil ──────────────────────────────────────────────
        st.markdown("### 👤 1. Profil de l'étudiant")
        col1, col2, col3 = st.columns(3)
        with col1:
            nom = st.text_input("Prénom (optionnel)", placeholder="Ex: Marie")
        with col2:
            age = st.number_input("Âge", min_value=17, max_value=40, value=20)
        with col3:
            genre = st.selectbox("Genre", ["Masculin", "Féminin", "Autre / Ne pas préciser"])

        col4, col5 = st.columns(2)
        with col4:
            filiere = st.selectbox("Filière", [
                "Informatique", "Mathématiques", "Physique", "Chimie",
                "Biologie", "Sciences de la Terre", "Autre"
            ])
        with col5:
            niveau = st.selectbox("Niveau", ["Licence 1", "Licence 2", "Licence 3", "Master 1", "Master 2", "Doctorat"])

        st.divider()

        # ── Section 2 : Numérique ───────────────────────────────────────────
        st.markdown("### 💻 2. Accès au numérique")
        col6, col7 = st.columns(2)
        with col6:
            acces_internet = st.selectbox("Avez-vous accès à Internet ?", [
                "Oui, régulièrement", "Oui, mais irrégulièrement", "Rarement", "Non"
            ])
        with col7:
            type_connexion = st.selectbox("Type de connexion principale", [
                "Mobile data (4G/3G)", "WiFi à domicile", "WiFi du campus", "Cybercafé", "Aucune"
            ])

        outil_num = st.selectbox("Outil numérique le plus utilisé pour les études", [
            "Smartphone", "Ordinateur portable", "Tablette", "Ordinateur de bureau (salle info)", "Aucun"
        ])
        heures_etude = st.slider("Heures d'étude personnelle par jour (en dehors des cours)", 0, 12, 3)

        st.divider()

        # ── Section 3 : Transport & Logement ───────────────────────────────
        st.markdown("### 🚌 3. Transport & Logement")
        col8, col9 = st.columns(2)
        with col8:
            transport = st.selectbox("Moyen de transport principal", [
                "À pied", "Moto-taxi", "Bus / Taxi", "Voiture personnelle", "Vélo"
            ])
        with col9:
            duree_trajet = st.selectbox("Durée du trajet domicile ↔ université", [
                "Moins de 15 min", "15 – 30 min", "30 – 60 min", "1h – 2h", "Plus de 2h"
            ])

        logement = st.selectbox("Type de logement", [
            "Résidence universitaire (campus)", "Location seul(e)", "Location en colocation",
            "Chez les parents / famille", "Autre"
        ])

        st.divider()

        # ── Section 4 : Satisfaction ────────────────────────────────────────
        st.markdown("### ⭐ 4. Satisfaction & difficultés")
        col10, col11 = st.columns(2)
        with col10:
            satisfaction_cours = st.select_slider(
                "Satisfaction globale envers les cours",
                options=["Très insatisfait", "Insatisfait", "Neutre", "Satisfait", "Très satisfait"],
                value="Neutre"
            )
        with col11:
            satisfaction_infra = st.select_slider(
                "Satisfaction envers les infrastructures",
                options=["Très insatisfait", "Insatisfait", "Neutre", "Satisfait", "Très satisfait"],
                value="Neutre"
            )

        difficulte = st.selectbox("Principale difficulté rencontrée dans vos études", [
            "Manque de ressources financières", "Manque de matériel informatique",
            "Connexion internet insuffisante", "Surcharge de cours",
            "Problèmes de transport", "Qualité des enseignements",
            "Manque de soutien pédagogique", "Autre"
        ])

        st.divider()

        # ── Section 5 : Situation socio-économique ──────────────────────────
        st.markdown("### 💰 5. Situation socio-économique")
        col12, col13 = st.columns(2)
        with col12:
            emploi = st.radio("Exercez-vous un emploi en parallèle ?", ["Oui", "Non"], horizontal=True)
        with col13:
            bourse = st.radio("Bénéficiez-vous d'une bourse ?", ["Oui", "Non", "En attente"], horizontal=True)

        st.divider()

        # ── Section 6 : Suggestion ──────────────────────────────────────────
        st.markdown("### 💬 6. Votre suggestion")
        suggestion = st.text_area(
            "Quelle amélioration suggérez-vous pour vos conditions d'études ?",
            placeholder="Ex: Plus de salles informatiques, meilleur WiFi sur le campus, ...",
            height=100
        )

        st.markdown("<br>", unsafe_allow_html=True)
        soumis = st.form_submit_button("✅ Soumettre ma réponse", use_container_width=True)

    if soumis:
        data = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "nom": nom if nom else "Anonyme",
            "age": age, "genre": genre,
            "filiere": filiere, "niveau": niveau,
            "acces_internet": acces_internet, "type_connexion": type_connexion,
            "heures_etude_jour": heures_etude,
            "transport": transport, "duree_trajet": duree_trajet,
            "satisfaction_cours": satisfaction_cours,
            "satisfaction_infra": satisfaction_infra,
            "difficulte_principale": difficulte,
            "emploi_etudiant": emploi, "bourse": bourse,
            "logement": logement,
            "outil_numerique_prefere": outil_num,
            "suggestion": suggestion
        }
        sauvegarder_reponse(data)
        st.success("🎉 Merci ! Votre réponse a bien été enregistrée.")
        st.balloons()


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 2 : TABLEAU DE BORD
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "📊 Tableau de bord":

    st.markdown("<h1>📊 Tableau de bord analytique</h1>", unsafe_allow_html=True)

    df = charger_donnees()

    if df.empty:
        st.info("Aucune donnée collectée pour le moment. Remplissez d'abord le formulaire !")
        st.stop()

    # ── KPIs ────────────────────────────────────────────────────────────────
    total = len(df)
    pct_internet = round((df["acces_internet"].isin(["Oui, régulièrement", "Oui, mais irrégulièrement"]).sum() / total) * 100, 1) if total else 0
    moy_heures = round(df["heures_etude_jour"].mean(), 1) if "heures_etude_jour" in df.columns else 0
    pct_bourse = round((df["bourse"] == "Oui").sum() / total * 100, 1) if total else 0

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("📝 Réponses totales", total)
    k2.metric("🌐 Ont accès à Internet", f"{pct_internet}%")
    k3.metric("⏱️ Heures d'étude / jour", f"{moy_heures}h")
    k4.metric("🎓 Boursiers", f"{pct_bourse}%")

    st.markdown("---")

    # ── Graphiques ──────────────────────────────────────────────────────────
    PLOT_BG   = "#12121A"
    PLOT_FONT = "#E8E8F0"
    COLORS    = ["#00C853","#FFD600","#FF3D00","#00B0FF","#CE93D8","#80CBC4","#FFAB40","#EF9A9A"]

    def style_fig(fig):
        fig.update_layout(
            plot_bgcolor=PLOT_BG, paper_bgcolor=PLOT_BG,
            font=dict(color=PLOT_FONT, family="Sora"),
            margin=dict(t=40, b=20, l=20, r=20),
            legend=dict(bgcolor=PLOT_BG, bordercolor="#1E1E2E")
        )
        fig.update_xaxes(gridcolor="#1E1E2E", zerolinecolor="#1E1E2E")
        fig.update_yaxes(gridcolor="#1E1E2E", zerolinecolor="#1E1E2E")
        return fig

    # Ligne 1 : Filière + Niveau
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("#### 🏫 Répartition par filière")
        tmp1 = df["filiere"].value_counts().reset_index()
        fig1 = px.bar(tmp1, x="count", y="filiere", orientation="h",
                      color="filiere", color_discrete_sequence=COLORS)
        fig1.update_layout(showlegend=False)
        fig1 = style_fig(fig1)
        st.plotly_chart(fig1, use_container_width=True)

    with c2:
        st.markdown("#### 📚 Répartition par niveau")
        fig2 = px.pie(df, names="niveau", color_discrete_sequence=COLORS, hole=0.45)
        fig2 = style_fig(fig2)
        st.plotly_chart(fig2, use_container_width=True)

    # Ligne 2 : Internet + Transport
    c3, c4 = st.columns(2)
    with c3:
        st.markdown("#### 🌐 Accès à Internet")
        tmp3 = df["acces_internet"].value_counts().reset_index()
        fig3 = px.bar(tmp3, x="acces_internet", y="count",
                      color="acces_internet", color_discrete_sequence=COLORS)
        fig3.update_layout(showlegend=False)
        fig3 = style_fig(fig3)
        st.plotly_chart(fig3, use_container_width=True)

    with c4:
        st.markdown("#### 🚌 Moyens de transport")
        fig4 = px.pie(df, names="transport", color_discrete_sequence=COLORS, hole=0.45)
        fig4 = style_fig(fig4)
        st.plotly_chart(fig4, use_container_width=True)

    # Ligne 3 : Satisfaction cours + Infra
    c5, c6 = st.columns(2)
    ordre_sat = ["Très insatisfait", "Insatisfait", "Neutre", "Satisfait", "Très satisfait"]
    with c5:
        st.markdown("#### ⭐ Satisfaction des cours")
        sat_cours = df["satisfaction_cours"].value_counts().reindex(ordre_sat, fill_value=0).reset_index()
        sat_cours.columns = ["satisfaction", "count"]
        fig5 = px.bar(sat_cours, x="satisfaction", y="count",
                      color="satisfaction", color_discrete_sequence=COLORS)
        fig5.update_layout(showlegend=False)
        fig5 = style_fig(fig5)
        st.plotly_chart(fig5, use_container_width=True)

    with c6:
        st.markdown("#### 🏗️ Satisfaction des infrastructures")
        sat_infra = df["satisfaction_infra"].value_counts().reindex(ordre_sat, fill_value=0).reset_index()
        sat_infra.columns = ["satisfaction", "count"]
        fig6 = px.bar(sat_infra, x="satisfaction", y="count",
                      color="satisfaction", color_discrete_sequence=COLORS)
        fig6.update_layout(showlegend=False)
        fig6 = style_fig(fig6)
        st.plotly_chart(fig6, use_container_width=True)

    # Ligne 4 : Difficultés + Logement
    c7, c8 = st.columns(2)
    with c7:
        st.markdown("#### ⚠️ Principales difficultés")
        tmp7 = df["difficulte_principale"].value_counts().reset_index()
        fig7 = px.bar(tmp7, x="count", y="difficulte_principale", orientation="h",
                      color="difficulte_principale", color_discrete_sequence=COLORS)
        fig7.update_layout(showlegend=False)
        fig7 = style_fig(fig7)
        st.plotly_chart(fig7, use_container_width=True)

    with c8:
        st.markdown("#### 🏠 Type de logement")
        fig8 = px.pie(df, names="logement", color_discrete_sequence=COLORS, hole=0.45)
        fig8 = style_fig(fig8)
        st.plotly_chart(fig8, use_container_width=True)

    # Ligne 5 : Heures d'étude (histogramme)
    st.markdown("#### ⏱️ Distribution des heures d'étude par jour")
    fig9 = px.histogram(df, x="heures_etude_jour", nbins=12,
                        color_discrete_sequence=COLORS)
    fig9 = style_fig(fig9)
    st.plotly_chart(fig9, use_container_width=True)

    # Tableau récent
    st.markdown("#### 📄 10 dernières réponses")
    cols_display = ["timestamp","filiere","niveau","acces_internet","satisfaction_cours","difficulte_principale"]
    cols_ok = [c for c in cols_display if c in df.columns]
    st.dataframe(df[cols_ok].tail(10).reset_index(drop=True), use_container_width=True)


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 3 : EXPORT
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "📥 Exporter les données":

    st.markdown("""
    <div style='
        background: linear-gradient(160deg, #0A0A0F 0%, #1A0800 60%, #0A0A0F 100%);
        border: 1px solid #FF8C00;
        border-radius: 16px;
        padding: 32px 40px;
        margin-bottom: 24px;
    '>
        <p style='color:#FF8C00; font-size:2rem; font-weight:800; margin:0;'>📥 Export des données</p>
        <p style='color:#FFB347; font-size:0.95rem; margin-top:8px; margin-bottom:0;'>
            Téléchargez les données collectées et consultez les statistiques descriptives.
        </p>
    </div>
    """, unsafe_allow_html=True)

    df = charger_donnees()

    if df.empty:
        st.info("Aucune donnée à exporter pour le moment.")
        st.stop()

    st.markdown(f"<p style='color:#FFB347;'><strong style='color:#FF8C00;'>{len(df)}</strong> réponse(s) disponibles pour l'export.</p>", unsafe_allow_html=True)
    st.dataframe(df, use_container_width=True)

    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Télécharger en CSV",
        data=csv,
        file_name=f"campusvoix_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
        mime="text/csv",
        use_container_width=True
    )

    # Statistiques descriptives
    st.markdown("---")
    st.markdown("<h3 style='color:#FF8C00;'>📐 Statistiques descriptives</h3>", unsafe_allow_html=True)
    num_cols = df.select_dtypes(include="number").columns.tolist()
    if num_cols:
        st.markdown("<h4 style='color:#FFB347;'>🔢 Variables numériques</h4>", unsafe_allow_html=True)
        stats = df[num_cols].describe().round(2)
        stats.index = [
            "Nombre de valeurs",
            "Moyenne",
            "Écart-type",
            "Minimum",
            "1er quartile (25%)",
            "Médiane (50%)",
            "3ème quartile (75%)",
            "Maximum"
        ]
        st.dataframe(stats, use_container_width=True)

    st.markdown("<h4 style='color:#FFB347;'>📊 Fréquence des réponses par champ</h4>", unsafe_allow_html=True)
    champs_texte = {
        "genre":                  "👤 Genre",
        "filiere":                "🏫 Filière",
        "niveau":                 "📚 Niveau",
        "acces_internet":         "🌐 Accès Internet",
        "type_connexion":         "📡 Type de connexion",
        "transport":              "🚌 Transport",
        "duree_trajet":           "⏱️ Durée du trajet",
        "satisfaction_cours":     "⭐ Satisfaction des cours",
        "satisfaction_infra":     "🏗️ Satisfaction infrastructures",
        "difficulte_principale":  "⚠️ Difficulté principale",
        "emploi_etudiant":        "💼 Emploi en parallèle",
        "bourse":                 "🎓 Bourse",
        "logement":               "🏠 Logement",
        "outil_numerique_prefere":"💻 Outil numérique préféré",
    }

    cols = st.columns(2)
    for i, (col_name, label) in enumerate(champs_texte.items()):
        if col_name in df.columns:
            freq = df[col_name].value_counts().reset_index()
            freq.columns = ["Réponse", "Nombre"]
            freq["Pourcentage"] = (freq["Nombre"] / len(df) * 100).round(1).astype(str) + "%"
            with cols[i % 2]:
                st.markdown(f"<p style='color:#FF8C00; font-weight:700;'>{label}</p>", unsafe_allow_html=True)
                st.dataframe(freq, use_container_width=True, hide_index=True)
