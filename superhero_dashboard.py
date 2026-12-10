import streamlit as st
from PIL import Image

heroes = {
    "Optimus Prime": {
        "Real Name": "Optimus Prime (formerly Orion Pax)",
        "Affiliation": "Autobot faction",
        "Rank": "Leader",
        "Weapons": "Ion Blaster, Energon Axe",
        "Alternate Mode": "Red and Blue Freightliner FL86 cab over flat nose semi truck",
        "image": "prime.png",
        "image2": "altmode.png",
        "Background": (
            "Originally a humble data clerk named Orion Pax on the mechanical planet Cybertron, "
            "he was mortally wounded when Megatron and the Decepticons began their brutal civil war. "
            "Rebuilt by Alpha Trion and deemed worthy of the Matrix of Leadership, he was reborn as "
            "Optimus Prime—a compassionate yet formidable warrior fighting to protect all sentient life "
            "across Cybertron and Earth."
        ),
        "Creators": (
            "Optimus Prime originated from a Japanese Diaclone toy designed by Shōji Kawamori and Kōjin Ōno "
            "for Takara. When Hasbro brought the line to America in 1984, Marvel Comics writer Denny O'Neil "
            "coined the name 'Optimus Prime,' while writer Bob Budiansky crafted his noble personality, "
            "tech specs, and backstory—later brought to iconic life by voice actor Peter Cullen."
        ),
        "theme": {
            "bg": "#D9E2EC",
            "text": "#102A43",
            "accent": "#0077FF",
            "box_bg": "#BCCCDC"
        }
    },
    "Spider-Man": {
        "Real Name": "Peter Parker",
        "Affiliation": "Avengers, Fantastic Four, Defenders, SHIELD",
        "Abilities": "Spider based powers",
        "Residence": "Queens, New York City",
        "image": "spidey.png",
        "Background": (
            "Orphaned at a young age and raised by his Aunt May and Uncle Ben in Queens, brilliant high "
            "school student Peter Parker was bitten by a radioactive spider during a science exhibit. "
            "After failing to stop a burglar who later took his Uncle Ben's life, Peter learned the "
            "defining lesson that 'with great power comes great responsibility,' dedicating his genius "
            "intellect and spider-like abilities to protecting New York City."
        ),
        "Creators": (
            "Spider-Man was co-created by Marvel Comics writer Stan Lee and artist Steve Ditko, "
            "debuting in Amazing Fantasy #15 (August 1962). Lee wanted a relatable teenage hero who wasn't "
            "just a sidekick, while Ditko designed the iconic red-and-blue webbed costume, mechanical "
            "web-shooters, and expressive eyes."
        ),
        "theme": {
            "bg": "#ED1D24",
            "text": "#FFFFFF",
            "accent": "#FFFFFF",
            "box_bg": "#B8141A"
        }
    },
    "Ben 10": {
        "Real Name": "Ben Tennyson",
        "Affiliation": "The Plumbers",
        "Abilities": "The Omnitrix (A watch-like device capable of transforming its wielder into over 1 million aliens)",
        "Residence": "Bellwood, USA",
        "image": "ben.png",
        "image2": "bigbang.png",
        "Background": (
            "During a summer road trip with his cousin Gwen and Grandpa Max, 10-year-old Ben Tennyson "
            "discovered a mysterious alien pod containing the Omnitrix—a powerful device built by the "
            "Galvan scientist Azmuth. Fusing to his wrist, the watch allows Ben to shift his DNA into "
            "different alien species, propelling him from an ordinary kid into Earth's premier defender "
            "against intergalactic threats like Vilgax."
        ),
        "Creators": (
            "Ben 10 was created by 'Man of Action'—a creative collective of comic book writers and artists "
            "consisting of Duncan Rouleau, Joe Casey, Joe Kelly, and Steven T. Seagle—and produced by "
            "Cartoon Network Studios, premiering in December 2005 with character designs led by Dave Johnson."
        ),
        "theme": {
            "bg": "#0D0D0D",
            "text": "#FFFFFF",
            "accent": "#76FF03",
            "box_bg": "#1F1F1F"
        }
    },
    "Superman": {
        "Real Name": "Kal-El / Clark Kent",
        "Affiliation": "Justice League, Daily Planet",
        "Abilities": "Solar-powered flight, super strength, heat vision, freeze breath, invulnerability",
        "Residence": "Metropolis",
        "image": "superman.png",
        "Background": (
            "Born Kal-El on the doomed alien world of Krypton, he was rocketed to Earth as an infant by his "
            "parents Jor-El and Lara just moments before their planet's destruction. Found and raised in "
            "Smallville, Kansas by Jonathan and Martha Kent as Clark Kent, he discovered that Earth's yellow "
            "sun granted him extraordinary abilities, inspiring him to champion truth and justice in Metropolis."
        ),
        "Creators": (
            "Superman was created by writer Jerry Siegel and artist Joe Shuster, making his historic debut "
            "in Action Comics #1 (June 1938). Drawing from science fiction, mythology, and their own "
            "experiences as children of immigrants, Siegel and Shuster established the foundational archetype "
            "of the modern superhero."
        ),
        "theme": {
            "bg": "#0033A0",
            "text": "#FFFFFF",
            "accent": "#FFD100",
            "box_bg": "#C8102E"
        }
    },
    "Avatar Aang": {
        "Real Name": "Aang",
        "Affiliation": "Air Nomads, Team Avatar",
        "Abilities": "Mastery of all four elements (Air, Water, Earth, Fire), Energybending, Avatar State",
        "Residence": "Southern Air Temple / Republic City",
        "image": "aang.png",
        "image2": "avatarstate.png",
        "Background": (
            "Raised by the monks of the Southern Air Temple, twelve-year-old Aang fled after learning he "
            "was the Avatar—the sole person capable of bending all four elements and maintaining world balance. "
            "Trapped in an iceberg during a storm for a century, he awakened into a world ravaged by the Fire "
            "Nation's Hundred Year War and embarked on a global journey with his friends to master the elements "
            "and restore peace."
        ),
        "Creators": (
            "Avatar Aang was co-created by Michael Dante DiMartino and Bryan Konietzko for Nickelodeon's "
            "Avatar: The Last Airbender, which premiered in February 2005. Inspired by East Asian martial arts, "
            "Buddhism, and anime, they crafted Aang as a playful, pacifist hero voiced by Zach Tyler Eisen."
        ),
        "theme": {
            "bg": "#F4E8C1",
            "text": "#3B2818",
            "accent": "#D95D39",
            "box_bg": "#E2CFA3"
        }
    }
}

villains = {
    "Optimus Prime": {
        "Name": "Megatron",
        "Affiliation": "Decepticon faction",
        "Rank": "Supreme Leader",
        "Weapons": "Fusion Cannon, Energon Mace",
        "Alternate Mode": "Walther P38 Pistol / Cybertronian Tank",
        "image": "megatron.png",
        "Background": (
            "Forged in the brutal gladiatorial pits of Kaon, Megatron rose from a humble miner to a "
            "charismatic revolutionary seeking to overthrow Cybertron's corrupt caste system. "
            "However, his ambition quickly curdled into ruthless tyranny, sparking a planet-destroying "
            "civil war against his former ally Orion Pax—now Optimus Prime."
        ),
        "Creators": (
            "Megatron's original design came from Takara's Japanese Microman 'Gun Robo' toy line before "
            "Hasbro adapted him in 1984. Marvel writer Bob Budiansky named him and wrote his ruthless "
            "gladiator backstory, while voice actor Frank Welker gave him his iconic raspy voice."
        )
    },
    "Spider-Man": {
        "Name": "Green Goblin (Norman Osborn)",
        "Affiliation": "Oscorp, Sinister Six",
        "Abilities": "Superhuman strength, Goblin Glider, Pumpkin Bombs",
        "Residence": "New York City",
        "image": "goblin.png",
        "Background": (
            "Ambitious industrialist and Oscorp CEO Norman Osborn exposed himself to an experimental "
            "strength-enhancing formula that granted him superhuman intellect and agility at the cost "
            "of his sanity. Donning a Halloween-inspired armored suit and armed with Pumpkin Bombs, "
            "he became Spider-Man's most personal nemesis after discovering Peter Parker's secret identity."
        ),
        "Creators": (
            "Created by writer Stan Lee and artist Steve Ditko, the Green Goblin debuted in The Amazing "
            "Spider-Man #14 (July 1964). Lee originally envisioned him as an ancient mythological demon "
            "released from a sarcophagus, while Ditko steered the character toward a high-tech human villain."
        )
    },
    "Ben 10": {
        "Name": "Vilgax",
        "Affiliation": "Chimera Sui Generis Warlord",
        "Abilities": "Immense strength, cybernetic enhancements, master combatant",
        "Residence": "Vilgaxia",
        "image": "vilgax.png",
        "Background": (
            "A ruthless intergalactic conqueror feared across ten galaxies, Vilgax hunted down the "
            "Omnitrix to build an unstoppable army of alien transformations. After nearly dying in an "
            "explosion on his flagship, he rebuilt himself with massive cybernetic enhancements, becoming "
            "ten-year-old Ben Tennyson's deadliest recurring adversary."
        ),
        "Creators": (
            "Vilgax was created by the Man of Action collective and designed by character artist Dave Johnson "
            "for the 2005 Ben 10 pilot, drawing visual inspiration from classic sci-fi overlords and "
            "H.P. Lovecraft's Cthulhu, and originally voiced by Steve Blum."
        )
    },
    "Superman": {
        "Name": "Lex Luthor",
        "Affiliation": "LexCorp, Legion of Doom",
        "Abilities": "Genius-level intellect, vast wealth, powered warsuit",
        "Residence": "Metropolis",
        "image": "lexluthor.png",
        "Background": (
            "A brilliant billionaire industrialist and scientist, Lex Luthor views Superman not as a savior, "
            "but as an alien threat whose godlike presence stifles human potential and overshadows Luthor's "
            "own achievements. Relying on intellect, political influence, and Kryptonite weaponry, he wages "
            "an endless ideological and technological war against the Man of Steel."
        ),
        "Creators": (
            "Created by Jerry Siegel and Joe Shuster, Lex Luthor first appeared in Action Comics #23 "
            "(April 1940) as a red-haired mad scientist before an artist's error rendered him bald in 1941—a "
            "look that stuck and evolved into the ruthless corporate mogul reinvented by John Byrne in 1986."
        )
    },
    "Avatar Aang": {
        "Name": "Fire Lord Ozai",
        "Affiliation": "Fire Nation Royal Family",
        "Abilities": "Master Firebending, Lightning Generation",
        "Residence": "Fire Nation Capital",
        "image": "ozai.png",
        "Background": (
            "The ruthless ruler of the Fire Nation during the final years of the Hundred Year War, Ozai "
            "usurped the throne after his father's death and scarred and banished his own son, Zuko, for "
            "speaking out of turn. Obsessed with absolute conquest, he planned to use Sozin's Comet to burn "
            "the Earth Kingdom to ashes and crown himself the Phoenix King."
        ),
        "Creators": (
            "Created by Michael Dante DiMartino and Bryan Konietzko, Fire Lord Ozai was deliberately kept "
            "in shadow until the third season of Avatar: The Last Airbender to build suspense, and was "
            "memorably voiced by Star Wars actor Mark Hamill."
        )
    }
}

supporting_cast = {
    "Optimus Prime": {
        "Name": "Bumblebee (B-127)",
        "Affiliation": "Autobot faction",
        "Role": "Scout & Espionage",
        "Alternate Mode": "Yellow Volkswagen Beetle / Chevrolet Camaro",
        "image": "bumblebee.png",
        "Background": (
            "One of the smallest and youngest Autobots on Cybertron, Bumblebee compensates for his lack "
            "of raw firepower with unmatched courage, agility, and stealth. Acting as Optimus Prime's "
            "trusted scout and messenger, he frequently forms close bonds with human allies on Earth."
        ),
        "Creators": (
            "Adapted from Takara's Micro Change 'VW Beetle' toy in 1984, Bumblebee was named and characterized "
            "by Bob Budiansky as the relatable 'little brother' of the Autobots, originally voiced by "
            "Dan Gilvezan in the Generation 1 animated series."
        )
    },
    "Spider-Man": {
        "Name": "Mary Jane Watson",
        "Affiliation": "Daily Bugle / Stark Industries",
        "Role": "Confidante, Actress & Supermodel",
        "Residence": "New York City",
        "image": "mj.png",
        "Background": (
            "Raised in a troubled household, Mary Jane Watson masked her insecurities behind a vibrant, "
            "carefree party-girl persona before becoming a successful model and actress. After secretly "
            "deducing that Peter Parker was Spider-Man, she became his emotional anchor, confidante, "
            "and eventual wife."
        ),
        "Creators": (
            "Teased for years as an unseen blind date by Stan Lee and Steve Ditko starting in 1965, "
            "Mary Jane finally made her full on-panel debut in The Amazing Spider-Man #42 (November 1966), "
            "drawn by artist John Romita Sr. with her famous line: 'Face it, Tiger... you just hit the jackpot!'"
        )
    },
    "Ben 10": {
        "Name": "Gwen Tennyson",
        "Affiliation": "The Plumbers",
        "Abilities": "Anodite mana manipulation, magic & martial arts",
        "Residence": "Bellwood, USA",
        "image": "gwen.png",
        "Background": (
            "Ben's sharp-witted, level-headed cousin who joined him and Grandpa Max on their cross-country "
            "summer road trip. Starting out with martial arts and a stolen magical spellbook from Charmcaster, "
            "Gwen eventually unlocked her Anodite heritage, mastering pink mana constructs and magic."
        ),
        "Creators": (
            "Created by Man of Action and designed by Dave Johnson for the original 2005 series, Gwen was "
            "crafted as the disciplined, strategic foil to Ben's impulsive personality, voiced by Meagan Smith "
            "in the original series and Ashley Johnson in the sequel series."
        )
    },
    "Superman": {
        "Name": "Lois Lane",
        "Affiliation": "Daily Planet",
        "Role": "Pulitzer Prize-Winning Investigative Journalist",
        "Residence": "Metropolis",
        "image": "loislane.png",
        "Background": (
            "Fearless, sharp-tongued, and fiercely dedicated to uncovering the truth, Lois Lane is the "
            "Daily Planet's star reporter and Clark Kent's closest partner. Often diving headfirst into "
            "danger to expose corruption, she became Superman's greatest confidante, moral compass, and wife."
        ),
        "Creators": (
            "Created by Jerry Siegel and Joe Shuster, Lois Lane debuted alongside Superman in Action Comics #1 "
            "(June 1938). Modeled visually on Joanne Carter (who later married Siegel) and inspired by pioneering "
            "journalist Nellie Bly, she broke molds as a career-driven heroine."
        )
    },
    "Avatar Aang": {
        "Name": "Katara",
        "Affiliation": "Southern Water Tribe, Team Avatar",
        "Abilities": "Master Waterbending, Healing, Bloodbending",
        "Residence": "Southern Water Tribe / Republic City",
        "image": "katara.png",
        "Background": (
            "The last remaining waterbender of the Southern Water Tribe, Katara discovered Aang frozen in "
            "an iceberg alongside her brother Sokka. Driven by compassion and fierce determination, she "
            "trained tirelessly to become a master waterbender and healer, serving as Aang's first bending "
            "teacher and emotional pillar."
        ),
        "Creators": (
            "Co-created by Michael Dante DiMartino and Bryan Konietzko, Katara was designed to embody the "
            "fluidity and adaptability of waterbending, serving as the heart and narrator of the series, "
            "voiced by Mae Whitman."
        )
    }
}

st.title("My favorite heroes")
st.info("Profiles on my favorite heroes")
st.divider()

hero_selector = st.selectbox("Select a hero:", list(heroes.keys()))
hero_data = heroes[hero_selector]
theme = hero_data["theme"]

page_style = f"""
<style>
    .stApp {{
        background-color: {theme['bg']};
        color: {theme['text']};
    }}
    
    header[data-testid="stHeader"] {{
        background-color: transparent;
    }}

    h1, h2, h3, strong {{
        color: {theme['accent']} !important;
    }}

    p, label {{
        color: {theme['text']} !important;
    }}

    div[data-testid="stAlert"], div[data-testid="stAlert"] > div {{
        background-color: {theme['box_bg']} !important;
        color: {theme['text']} !important;
        border-left: 5px solid {theme['accent']} !important;
    }}

    div.stButton > button,
    button[data-testid="stBaseButton-secondary"] {{
        background-color: {theme['box_bg']} !important;
        color: {theme['text']} !important;
        border: 2px solid {theme['accent']} !important;
    }}

    div.stButton > button p,
    button[data-testid="stBaseButton-secondary"] p {{
        color: {theme['text']} !important;
    }}

    div.stButton > button:hover,
    button[data-testid="stBaseButton-secondary"]:hover {{
        border-color: {theme['text']} !important;
        opacity: 0.9;
    }}
</style>
"""
st.markdown(page_style, unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    img1 = Image.open(hero_data["image"])
    st.image(img1, caption=hero_selector, width=350)
    
    if "image2" in hero_data:
        img2 = Image.open(hero_data["image2"])
        st.image(img2, caption=f"{hero_selector} - Alternate Form", width=350)

with col2:
    st.subheader(hero_selector)
    
    for key, value in hero_data.items():
        if key not in ["image", "image2", "Background", "Creators", "theme"]:
            st.write(f"**{key}:** {value}")

st.divider()

st.subheader("📖 Origin & Background")
st.write(hero_data["Background"])

st.divider()

read_creators = st.radio(
    "Do you want to read about the creative minds behind this character?",
    options=["No", "Yes"],
    horizontal=True
)

if read_creators == "Yes":
    st.subheader("✍️ Creative Minds")
    st.write(hero_data["Creators"])

st.divider()

st.subheader("🌍 Explore Their Universe")
st.write(f"Want to see who fights alongside—or stands against—**{hero_selector}**? Click a button below:")

btn_col1, btn_col2 = st.columns(2)

with btn_col1:
    show_villain = st.button("😈 Show Iconic Villain")

with btn_col2:
    show_ally = st.button("🤝 Show Supporting Cast")

if show_villain:
    villain_data = villains[hero_selector]
    v_col1, v_col2 = st.columns(2)
    with v_col1:
        v_img = Image.open(villain_data["image"])
        st.image(v_img, caption=villain_data["Name"], width=350)
    with v_col2:
        st.subheader(villain_data["Name"])
        for key, value in villain_data.items():
            if key not in ["Name", "image", "Background", "Creators"]:
                st.write(f"**{key}:** {value}")
    
    st.subheader("📖 Origin & Background")
    st.write(villain_data["Background"])
    st.subheader("✍️ Creative Minds")
    st.write(villain_data["Creators"])

if show_ally:
    ally_data = supporting_cast[hero_selector]
    a_col1, a_col2 = st.columns(2)
    with a_col1:
        a_img = Image.open(ally_data["image"])
        st.image(a_img, caption=ally_data["Name"], width=350)
    with a_col2:
        st.subheader(ally_data["Name"])
        for key, value in ally_data.items():
            if key not in ["Name", "image", "Background", "Creators"]:
                st.write(f"**{key}:** {value}")
    
    st.subheader("📖 Origin & Background")
    st.write(ally_data["Background"])
    st.subheader("✍️ Creative Minds")
    st.write(ally_data["Creators"])