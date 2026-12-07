import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

# ==========================================
# 1. USTAWIENIA I ZMIENNE
# ==========================================

fig, ax = plt.subplots(figsize=(9, 10))

# Kolor świątecznego, zimowego tła
ax.set_facecolor("#102A43")
fig.patch.set_facecolor("#102A43")

# Zakres osi
ax.set_xlim(0, 10)
ax.set_ylim(0, 12)

# Wyłączenie osi
ax.axis("off")

# ==========================================
# 2. FUNKCJA RYSUJĄCA PŁATKI ŚNIEGU
# ==========================================

def rysuj_snieg(x, y, rozmiar):
    """Rysuje pojedynczy płatek śniegu."""
    ax.text(
        x, y, "*",
        fontsize=rozmiar,
        color="white",
        ha="center",
        va="center"
    )

# ==========================================
# 3. ŚWIĄTECZNE TŁO
# ==========================================

# Księżyc
ksiezyc = patches.Circle(
    (8.5, 10.5), 0.6,
    color="#FFD166"
)
ax.add_patch(ksiezyc)

# Gwiazdki na niebie
for i in range(25):
    x = random.uniform(0.3, 9.7)
    y = random.uniform(7.5, 11.8)

    # Instrukcja warunkowa if
    if i % 2 == 0:
        ax.scatter(x, y, color="#FFD166", s=20)
    else:
        ax.scatter(x, y, color="white", s=10)

# Śnieg na ziemi
ziemia = patches.Rectangle(
    (0, 0), 10, 2,
    color="#EAF6FF"
)
ax.add_patch(ziemia)

# ==========================================
# 4. RYSOWANIE BAŁWANA
# ==========================================

# Dolna kula bałwana
dolna_kula = patches.Circle(
    (5, 2.8), 1.65,
    facecolor="white",
    edgecolor="#B8DCEB",
    linewidth=3
)
ax.add_patch(dolna_kula)

# Środkowa kula bałwana
srodkowa_kula = patches.Circle(
    (5, 5.3), 1.25,
    facecolor="white",
    edgecolor="#B8DCEB",
    linewidth=3
)
ax.add_patch(srodkowa_kula)

# Głowa bałwana
glowa = patches.Circle(
    (5, 7.4), 0.95,
    facecolor="white",
    edgecolor="#B8DCEB",
    linewidth=3
)
ax.add_patch(glowa)

# ==========================================
# 5. CZAPKA MIKOŁAJA
# ==========================================

# Czerwona część czapki
czapka = patches.Polygon(
    [(4.15, 8.05), (4.35, 9.7),
     (6.2, 8.2), (5.9, 8.05)],
    closed=True,
    facecolor="#D62828",
    edgecolor="#8B0000",
    linewidth=2
)
ax.add_patch(czapka)

# Biały pompon
pompon = patches.Circle(
    (4.35, 9.7), 0.18,
    color="white"
)
ax.add_patch(pompon)

# Białe obszycie czapki
obszycie = patches.Rectangle(
    (4.05, 7.95), 1.95, 0.25,
    facecolor="white",
    edgecolor="#B8DCEB",
    linewidth=1
)
ax.add_patch(obszycie)

# ==========================================
# 6. TWARZ BAŁWANA
# ==========================================

# Oczy
for x in [4.65, 5.35]:
    oko = patches.Circle(
        (x, 7.55), 0.09,
        color="black"
    )
    ax.add_patch(oko)

# Nos z marchewki
nos = patches.Polygon(
    [(5, 7.3), (5, 7.05), (5.9, 7.25)],
    closed=True,
    facecolor="#FF8C00",
    edgecolor="#D2691E",
    linewidth=2
)
ax.add_patch(nos)

# Uśmiech z małych czarnych kółek
for x, y in [(4.65, 6.95), (4.85, 6.82),
             (5.1, 6.78), (5.35, 6.85)]:
    usmiech = patches.Circle(
        (x, y), 0.045,
        color="black"
    )
    ax.add_patch(usmiech)

# ==========================================
# 7. GUZIKI
# ==========================================

# Pętla rysująca guziki na brzuchu
for y in [5.6, 5.1, 4.6, 3.8, 3.2, 2.6]:
    guzik = patches.Circle(
        (5, y), 0.11,
        facecolor="#222222",
        edgecolor="#FFD166",
        linewidth=1
    )
    ax.add_patch(guzik)

# ==========================================
# 8. SZALIK
# ==========================================

# Główna część szalika
szalik = patches.Rectangle(
    (4.05, 6.15), 1.9, 0.3,
    facecolor="#D62828",
    edgecolor="#8B0000",
    linewidth=2
)
ax.add_patch(szalik)

# Zwisająca część szalika
szalik_zwis = patches.Rectangle(
    (5.55, 5.35), 0.3, 0.95,
    facecolor="#D62828",
    edgecolor="#8B0000",
    linewidth=2
)
ax.add_patch(szalik_zwis)

# Frędzle szalika
for y in [5.4, 5.55]:
    ax.plot([5.55, 5.85], [y, y - 0.15],
            color="#FFD166", linewidth=2)

# ==========================================
# 9. RĘCE Z GAŁĘZI
# ==========================================

# Lewa ręka
ax.plot([3.9, 2.8, 2.3], [5.5, 6.0, 6.4],
        color="#704214", linewidth=5)

# Prawa ręka
ax.plot([6.1, 7.2, 7.7], [5.5, 6.0, 6.4],
        color="#704214", linewidth=5)

# Dodatkowe gałązki
ax.plot([2.8, 2.5], [6.0, 6.4],
        color="#704214", linewidth=3)

ax.plot([7.2, 7.5], [6.0, 6.4],
        color="#704214", linewidth=3)

# ==========================================
# 10. PŁATKI ŚNIEGU
# ==========================================

# Pętla tworząca 60 płatków śniegu
for i in range(60):
    x = random.uniform(0, 10)
    y = random.uniform(0, 12)
    rozmiar = random.randint(10, 22)

    # Warunek: płatki mają różne rozmiary
    if y > 8:
        rozmiar += 5

    rysuj_snieg(x, y, rozmiar)

# ==========================================
# 11. NAPIS ŚWIĄTECZNY
# ==========================================

ax.text(
    5, 11.3,
    "WESOŁYCH ŚWIĄT!",
    fontsize=22,
    color="#FFD166",
    fontweight="bold",
    ha="center"
)

ax.text(
    5, 0.7,
    "Magicznych i śnieżnych Świąt!",
    fontsize=13,
    color="#102A43",
    fontweight="bold",
    ha="center"
)

# ==========================================
# 12. WYŚWIETLENIE RYSUNKU
# ==========================================

plt.show()
