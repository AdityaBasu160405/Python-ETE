import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Wildlife Monitoring and Animal Behaviour Dashboard",
    layout="wide",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@600;800&family=JetBrains+Mono:wght@400;700&display=swap');

    .stApp { background-color: #FFFFFF; color: #000000; font-family: 'JetBrains Mono', monospace; }
    [data-testid="stSidebar"] { background-color: #E8F5E9; border-right: 3px solid #000000; }
    h1, h2, h3 { font-family: 'Orbitron', sans-serif !important; color: #0B3D0B !important; letter-spacing: 0.5px; }

    .hud-banner {
        background: #0B3D0B;
        color: #FFFFFF;
        border: 3px solid #000000;
        box-shadow: 5px 5px 0px #000000;
        padding: 16px 20px;
        margin-bottom: 16px;
    }
    .hud-title { font-family: 'Orbitron', sans-serif; font-size: 1.55rem; font-weight: 800; color: #FFFFFF; margin: 0; }
    .hud-sub { font-size: 0.85rem; color: #A5D6A7; margin-top: 6px; }

    .xp-bar-wrap { background: #000000; border: 2px solid #FFFFFF; height: 14px; width: 100%; margin-top: 8px; }
    .xp-bar-fill { background: #66BB6A; height: 100%; transition: width 0.4s ease; }

    .badge-chip {
        display: inline-block;
        padding: 4px 10px;
        margin: 4px 6px 4px 0;
        border: 2px solid #000000;
        font-size: 0.75rem;
        font-weight: 700;
        box-shadow: 2px 2px 0px #000000;
    }
    .badge-unlocked { background: #2E7D32; color: #FFFFFF; }
    .badge-locked { background: #FFFFFF; color: #000000; opacity: 0.45; }

    div[data-testid="stMetric"] {
        background-color: #F4FBF4;
        border: 2px solid #000000;
        box-shadow: 4px 4px 0px #1B5E20;
        padding: 12px 16px;
    }
    [data-testid="stMetricValue"] { font-family: 'Orbitron', sans-serif; color: #0B3D0B; }
    [data-testid="stMetricLabel"] { color: #000000; font-weight: 700; }

    div[role="radiogroup"] {
        display: flex;
        justify-content: center;
        gap: 10px;
        background: #E8F5E9;
        border: 2px solid #000000;
        padding: 8px;
        box-shadow: 4px 4px 0px #000000;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load_data(file_path: str) -> pd.DataFrame:
    df = pd.read_csv(file_path)
    df["Observation_Date"] = pd.to_datetime(df["Observation_Date"])
    return df


df = load_data("wildlife_observations.csv")

# Q2: Sidebar Controls
st.sidebar.markdown("## RANGER CONSOLE")
zones = ["All Zones"] + sorted(df["Forest_Zone"].dropna().unique().tolist())
selected_zone = st.sidebar.selectbox("SECTOR / FOREST ZONE", options=zones)

all_species = sorted(df["Animal"].dropna().unique().tolist())
selected_species = st.sidebar.multiselect(
    "TARGET SPECIES TRACKER", options=all_species, default=all_species
)

filtered_df = df.copy()
if selected_zone != "All Zones":
    filtered_df = filtered_df[filtered_df["Forest_Zone"] == selected_zone]

if selected_species:
    filtered_df = filtered_df[filtered_df["Animal"].isin(selected_species)]
else:
    filtered_df = filtered_df.iloc[0:0]

# Gamification Engine: XP, Rank & Field Badges
total_observations = len(filtered_df)
unique_species = (
    filtered_df["Animal"].nunique() if total_observations > 0 else 0
)
avg_group_size = (
    filtered_df["Group_Size"].mean() if total_observations > 0 else 0.0
)
endangered_hits = (
    int((filtered_df["Conservation_Status"] == "Endangered").sum())
    if total_observations > 0
    else 0
)

xp_points = (
    (total_observations * 10)
    + (unique_species * 50)
    + (endangered_hits * 25)
)
max_xp = (
    (len(df) * 10)
    + (df["Animal"].nunique() * 50)
    + (int((df["Conservation_Status"] == "Endangered").sum()) * 25)
)
xp_pct = min(100, int((xp_points / max_xp) * 100)) if max_xp > 0 else 0

if xp_pct >= 80:
    rank = "APEX RANGER [LVL 4]"
elif xp_pct >= 50:
    rank = "FIELD WARDEN [LVL 3]"
elif xp_pct >= 20:
    rank = "BIO-TRACKER [LVL 2]"
else:
    rank = "RECON SCOUT [LVL 1]"

# Q1: Gamified Header Banner & Dataset Preview
st.markdown(
    f"""
    <div class="hud-banner">
        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap;">
            <div>
                <div class="hud-title">WILDLIFE MONITORING & ANIMAL BEHAVIOUR DASHBOARD</div>
                <div class="hud-sub">MISSION: Track reserve biodiversity, biometric telemetry & zone activity</div>
            </div>
            <div style="text-align:right;">
                <span style="background:#FFFFFF; color:#000000; padding:4px 10px; font-weight:800; border:2px solid #000000;">{rank}</span>
                <div style="font-size:0.8rem; margin-top:4px; color:#A5D6A7;">RECON XP: {xp_points} / {max_xp} ({xp_pct}%)</div>
            </div>
        </div>
        <div class="xp-bar-wrap"><div class="xp-bar-fill" style="width:{xp_pct}%;"></div></div>
    </div>
    """,
    unsafe_allow_html=True,
)

badges = [
    ("APEX PREDATOR", any(s in filtered_df["Animal"].values for s in ["Tiger", "Leopard"])),
    ("ENDANGERED WATCH", endangered_hits >= 10),
    ("MEGA-HERD SPOTTED", (filtered_df["Group_Size"].max() >= 15) if total_observations > 0 else False),
    ("FULL RESERVE SWEEP", selected_zone == "All Zones" and unique_species == df["Animal"].nunique()),
]
badge_html = "".join(
    f'<span class="badge-chip {"badge-unlocked" if unlocked else "badge-locked"}">'
    f'{"[UNLOCKED]" if unlocked else "[LOCKED]"} {name}</span>'
    for name, unlocked in badges
)
st.markdown(badge_html, unsafe_allow_html=True)

with st.expander("RAW TELEMETRY LOG: First 10 Observations", expanded=True):
    st.dataframe(df.head(10), use_container_width=True)

# Q2: HUD Summary Metrics
st.subheader("ACTIVE SECTOR TELEMETRY")
col1, col2, col3 = st.columns(3)
col1.metric("TOTAL SIGHTINGS", f"{total_observations}", f"{xp_pct}% Reserve Intel")
col2.metric("UNIQUE SPECIES", f"{unique_species} / {df['Animal'].nunique()}")
col3.metric("AVG GROUP SIZE", f"{avg_group_size:.2f} entities")
st.divider()

if filtered_df.empty:
    st.warning("ZERO SIGNALS DETECTED. Adjust Forest Zone or Target Species in the Ranger Console.")
    st.stop()

GREEN_PALETTE = ["#0B3D0B", "#1B5E20", "#2E7D32", "#43A047", "#66BB6A", "#A5D6A7"]
species_list = sorted(df["Animal"].unique())
species_colors = {
    species: GREEN_PALETTE[i % len(GREEN_PALETTE)]
    for i, species in enumerate(species_list)
}

plt.rcParams.update({
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FFFFFF",
    "axes.edgecolor": "#000000",
    "axes.labelcolor": "#000000",
    "xtick.color": "#000000",
    "ytick.color": "#000000",
    "text.color": "#000000",
})

# Pseudo-Gyroscope Compass Navigation (Q10 4-Sector Layout)
SECTORS = {
    "[N 000°] ANIMAL POPULATION": 0,
    "[E 090°] ANIMAL CHARACTERISTICS": 90,
    "[S 180°] OBSERVATION TRENDS": 180,
    "[W 270°] 3D WILDLIFE ANALYSIS": 270,
}

nav_col1, nav_col2 = st.columns([1, 4])
with nav_col2:
    st.markdown("**GYROSCOPE SECTOR SELECTOR**")
    active_sector = st.radio(
        "Select Compass Heading",
        options=list(SECTORS.keys()),
        horizontal=True,
        label_visibility="collapsed",
    )

bearing = SECTORS[active_sector]
with nav_col1:
    st.markdown(
        f"""
        <div style="display:flex; align-items:center; gap:12px; background:#F4FBF4; border:2px solid #000000; padding:6px 12px; box-shadow:3px 3px 0px #000000;">
            <svg width="54" height="54" viewBox="0 0 100 100">
                <circle cx="50" cy="50" r="45" fill="#FFFFFF" stroke="#000000" stroke-width="5"/>
                <circle cx="50" cy="50" r="34" fill="#E8F5E9" stroke="#1B5E20" stroke-width="2" stroke-dasharray="4 3"/>
                <text x="50" y="16" font-size="12" font-weight="bold" text-anchor="middle" fill="#000000">N</text>
                <text x="86" y="54" font-size="12" font-weight="bold" text-anchor="middle" fill="#000000">E</text>
                <text x="50" y="92" font-size="12" font-weight="bold" text-anchor="middle" fill="#000000">S</text>
                <text x="14" y="54" font-size="12" font-weight="bold" text-anchor="middle" fill="#000000">W</text>
                <g transform="rotate({bearing} 50 50)">
                    <polygon points="50,14 58,50 50,44 42,50" fill="#1B5E20" stroke="#000000" stroke-width="2"/>
                    <polygon points="50,86 58,50 50,56 42,50" fill="#A5D6A7" stroke="#000000" stroke-width="2"/>
                </g>
                <circle cx="50" cy="50" r="5" fill="#000000"/>
            </svg>
            <div>
                <div style="font-size:0.7rem; font-weight:700; color:#1B5E20;">GYRO HEADING</div>
                <div style="font-family:'Orbitron',sans-serif; font-size:1.1rem; font-weight:800; color:#000000;">{bearing:03d}° LOCK</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.write("")

# Sector N: Animal Population (Q3 + Q5)
if bearing == 0:
    st.subheader("SECTOR [N 000°]: SPECIES SIGHTINGS & CATEGORY SPLIT")
    pop_col1, pop_col2 = st.columns([2, 1])

    species_counts = (
        filtered_df["Animal"]
        .value_counts()
        .reset_index()
        .rename(columns={"Animal": "Animal Species", "count": "Observations"})
    )

    with pop_col1:
        fig_bar, ax_bar = plt.subplots(figsize=(8, 4.5))
        bar_colors = [species_colors[s] for s in species_counts["Animal Species"]]
        ax_bar.bar(
            species_counts["Animal Species"],
            species_counts["Observations"],
            color=bar_colors,
            edgecolor="#000000",
            linewidth=1.2,
        )
        ax_bar.set_title("Number of Observations per Animal Species", fontsize=13, fontweight="bold", color="#0B3D0B")
        ax_bar.set_xlabel("Animal Species", fontsize=11)
        ax_bar.set_ylabel("Number of Observations", fontsize=11)
        ax_bar.grid(axis="y", linestyle="--", color="#000000", alpha=0.2)
        plt.xticks(rotation=15)
        st.pyplot(fig_bar)
        plt.close(fig_bar)

    with pop_col2:
        st.markdown("**SPECIES ROSTER COUNTS**")
        st.dataframe(species_counts, use_container_width=True, hide_index=True)

    st.divider()

    with st.container():
        st.subheader("ANIMAL CATEGORY DISTRIBUTION (MAMMALS VS. BIRDS)")
        category_counts = filtered_df["Category"].value_counts()

        fig_pie, ax_pie = plt.subplots(figsize=(6, 4.5))
        wedges, texts, autotexts = ax_pie.pie(
            category_counts.values,
            labels=category_counts.index,
            autopct="%1.1f%%",
            startangle=140,
            colors=["#1B5E20", "#81C784"],
            wedgeprops={"edgecolor": "#000000", "linewidth": 1.3},
            textprops={"color": "#000000", "fontweight": "bold"},
        )
        if len(autotexts) > 0:
            autotexts[0].set_color("#FFFFFF")

        ax_pie.set_title("Proportion of Observations by Animal Category", fontsize=12, fontweight="bold", color="#0B3D0B")
        ax_pie.axis("equal")
        st.pyplot(fig_pie)
        plt.close(fig_pie)

# Sector E: Animal Characteristics (Q6 + Q7)
elif bearing == 90:
    st.subheader("SECTOR [E 090°]: BIOMETRIC MASS & VELOCITY")
    char_col1, char_col2 = st.columns(2)

    with char_col1:
        st.markdown("**ANIMAL WEIGHT DISTRIBUTION**")
        num_bins = st.slider("Histogram Bin Resolution", min_value=5, max_value=40, value=15, step=1)

        fig_hist, ax_hist = plt.subplots(figsize=(7, 5))
        ax_hist.hist(
            filtered_df["Weight_kg"],
            bins=num_bins,
            color="#2E7D32",
            edgecolor="#000000",
            linewidth=1.0,
            alpha=0.9,
        )
        ax_hist.set_title(f"Distribution of Animal Weights ({num_bins} Bins)", fontsize=12, fontweight="bold", color="#0B3D0B")
        ax_hist.set_xlabel("Weight (kg)", fontsize=11)
        ax_hist.set_ylabel("Frequency", fontsize=11)
        ax_hist.grid(axis="y", linestyle="--", color="#000000", alpha=0.2)
        st.pyplot(fig_hist)
        plt.close(fig_hist)

    with char_col2:
        st.markdown("**AGE VS. MOVEMENT SPEED BY SPECIES**")
        st.write("")
        fig_scat, ax_scat = plt.subplots(figsize=(7, 5))
        for species, group in filtered_df.groupby("Animal"):
            ax_scat.scatter(
                group["Age_Years"],
                group["Speed_kmph"],
                label=species,
                color=species_colors[species],
                alpha=0.9,
                edgecolors="#000000",
                linewidths=0.9,
                s=65,
            )
        ax_scat.set_title("Animal Age vs. Movement Speed", fontsize=12, fontweight="bold", color="#0B3D0B")
        ax_scat.set_xlabel("Age (Years)", fontsize=11)
        ax_scat.set_ylabel("Movement Speed (km/h)", fontsize=11)
        legend = ax_scat.legend(title="Species", bbox_to_anchor=(1.02, 1), loc="upper left", facecolor="#FFFFFF", edgecolor="#000000")
        legend.get_title().set_color("#0B3D0B")
        ax_scat.grid(True, linestyle="--", color="#000000", alpha=0.2)
        plt.tight_layout()
        st.pyplot(fig_scat)
        plt.close(fig_scat)

# Sector S: Observation Trends (Q4)
elif bearing == 180:
    st.subheader("SECTOR [S 180°]: TEMPORAL SIGHTING RADAR")

    trend_df = filtered_df.copy()
    trend_df["Year_Month"] = trend_df["Observation_Date"].dt.to_period("M").astype(str)
    monthly_counts = (
        trend_df.groupby("Year_Month")
        .size()
        .reset_index(name="Sightings")
        .sort_values("Year_Month")
    )

    fig_line, ax_line = plt.subplots(figsize=(10, 4.5))
    ax_line.plot(
        monthly_counts["Year_Month"],
        monthly_counts["Sightings"],
        marker="o",
        linestyle="-",
        linewidth=2.5,
        markersize=8,
        color="#1B5E20",
        markerfacecolor="#66BB6A",
        markeredgecolor="#000000",
        markeredgewidth=1.3,
    )
    ax_line.fill_between(monthly_counts["Year_Month"], monthly_counts["Sightings"], color="#A5D6A7", alpha=0.35)
    ax_line.set_title("Monthly Wildlife Observation Trends", fontsize=13, fontweight="bold", color="#0B3D0B")
    ax_line.set_xlabel("Observation Month", fontsize=11)
    ax_line.set_ylabel("Number of Sightings", fontsize=11)
    ax_line.grid(True, linestyle="--", color="#000000", alpha=0.2)
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(fig_line)
    plt.close(fig_line)

# Sector W: 3D Wildlife Analysis (Q8 + Q9 + Expander)
elif bearing == 270:
    st.subheader("SECTOR [W 270°]: 3D SPATIAL & BIOMETRIC TELEMETRY")

    preset_col1, preset_col2, preset_col3 = st.columns(3)
    if preset_col1.button("GIMBAL LOCK: ISO-45°", use_container_width=True):
        st.session_state.update({"s_elev": 25, "s_azim": 45, "b_elev": 25, "b_azim": 135})
    if preset_col2.button("GIMBAL LOCK: AERIAL TOP", use_container_width=True):
        st.session_state.update({"s_elev": 60, "s_azim": 90, "b_elev": 60, "b_azim": 90})
    if preset_col3.button("GIMBAL LOCK: GROUND LEVEL", use_container_width=True):
        st.session_state.update({"s_elev": 12, "s_azim": 210, "b_elev": 12, "b_azim": 225})

    col3d_1, col3d_2 = st.columns(2)

    with col3d_1:
        st.markdown("**3D SCATTER: AGE, WEIGHT & SPEED**")
        elev_angle = st.slider("Pitch (Elevation)", 10, 60, st.session_state.get("s_elev", 25), key="s_elev")
        azim_angle = st.slider("Yaw (Azimuth)", 0, 360, st.session_state.get("s_azim", 45), key="s_azim")

        fig_3d_scat = plt.figure(figsize=(8, 6), facecolor="#FFFFFF")
        ax_3d_scat = fig_3d_scat.add_subplot(111, projection="3d")
        ax_3d_scat.set_facecolor("#FFFFFF")

        for axis in [ax_3d_scat.xaxis, ax_3d_scat.yaxis, ax_3d_scat.zaxis]:
            axis.pane.fill = True
            axis.pane.set_facecolor("#F4FBF4")
            axis.pane.set_edgecolor("#000000")

        for species, group in filtered_df.groupby("Animal"):
            ax_3d_scat.scatter(
                group["Age_Years"],
                group["Weight_kg"],
                group["Speed_kmph"],
                label=species,
                color=species_colors[species],
                s=60,
                alpha=0.9,
                edgecolors="#000000",
                linewidths=0.8,
            )

        ax_3d_scat.set_title("3D Animal Physical Characteristics", fontsize=12, fontweight="bold", color="#0B3D0B")
        ax_3d_scat.set_xlabel("Age (Years)", labelpad=8)
        ax_3d_scat.set_ylabel("Weight (kg)", labelpad=10)
        ax_3d_scat.set_zlabel("Movement Speed (km/h)", labelpad=8)
        ax_3d_scat.view_init(elev=elev_angle, azim=azim_angle)
        ax_3d_scat.legend(title="Species", loc="upper left", fontsize=8, facecolor="#FFFFFF", edgecolor="#000000")
        plt.tight_layout()
        st.pyplot(fig_3d_scat)
        plt.close(fig_3d_scat)

    with col3d_2:
        st.markdown("**3D BAR: SIGHTINGS ACROSS FOREST ZONES**")
        bar_elev = st.slider("Pitch (Elevation)", 10, 60, st.session_state.get("b_elev", 25), key="b_elev")
        bar_azim = st.slider("Yaw (Azimuth)", 0, 360, st.session_state.get("b_azim", 135), key="b_azim")

        pivot_counts = pd.crosstab(filtered_df["Forest_Zone"], filtered_df["Animal"])
        zone_labels = pivot_counts.index.tolist()
        animal_labels = pivot_counts.columns.tolist()

        fig_3d_bar = plt.figure(figsize=(8, 6), facecolor="#FFFFFF")
        ax_3d_bar = fig_3d_bar.add_subplot(111, projection="3d")
        ax_3d_bar.set_facecolor("#FFFFFF")

        for axis in [ax_3d_bar.xaxis, ax_3d_bar.yaxis, ax_3d_bar.zaxis]:
            axis.pane.fill = True
            axis.pane.set_facecolor("#F4FBF4")
            axis.pane.set_edgecolor("#000000")

        x_pos, y_pos = np.meshgrid(np.arange(len(zone_labels)), np.arange(len(animal_labels)), indexing="ij")
        x_pos = x_pos.ravel()
        y_pos = y_pos.ravel()
        z_pos = np.zeros_like(x_pos)

        dx = dy = 0.45
        dz = pivot_counts.values.ravel()
        bar_colors_3d = [species_colors[animal_labels[y]] for y in y_pos]

        ax_3d_bar.bar3d(
            x_pos,
            y_pos,
            z_pos,
            dx,
            dy,
            dz,
            color=bar_colors_3d,
            edgecolor="#000000",
            linewidth=0.8,
            alpha=0.95,
        )

        ax_3d_bar.set_xticks(np.arange(len(zone_labels)) + dx / 2)
        ax_3d_bar.set_xticklabels(zone_labels, rotation=15, ha="right", fontsize=8)
        ax_3d_bar.set_yticks(np.arange(len(animal_labels)) + dy / 2)
        ax_3d_bar.set_yticklabels(animal_labels, fontsize=8)

        ax_3d_bar.set_title("Animal Sightings Across Forest Zones", fontsize=12, fontweight="bold", color="#0B3D0B")
        ax_3d_bar.set_xlabel("Forest Zone", labelpad=10)
        ax_3d_bar.set_ylabel("Animal Species", labelpad=10)
        ax_3d_bar.set_zlabel("Number of Observations", labelpad=8)
        ax_3d_bar.view_init(elev=bar_elev, azim=bar_azim)
        plt.tight_layout()
        st.pyplot(fig_3d_bar)
        plt.close(fig_3d_bar)

    with st.expander("VIEW FILTERED WILDLIFE OBSERVATIONS DATASET"):
        st.dataframe(filtered_df, use_container_width=True)