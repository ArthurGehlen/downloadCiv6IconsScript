import requests
from PIL import Image
from io import BytesIO
import os

BASE_URL = "https://raw.githubusercontent.com/EmperorPinguin/Civ6-Icons/main/Images/LeaderIcons/"

civs = [
    ("america",   "Teddy Roosevelt"),
    ("arabia",    "Saladin"),
    ("brazil",    "Pedro II"),
    ("china",     "Qin Shi Huang"),
    ("england",   "Victoria"),
    ("egypt",     "Cleopatra"),
    ("france",    "Catherine de Medici"),
    ("germany",   "Frederick Barbarossa"),
    ("greece",    "Pericles"),
    ("india",     "Gandhi"),
    ("japan",     "Hojo Tokimune"),
    ("kongo",     "Mvemba a Nzinga"),
    ("norway",    "Harald Hardrada"),
    ("rome",      "Trajan"),
    ("russia",    "Peter"),
    ("scythia",   "Tomyris"),
    ("spain",     "Philip II"),
    ("sumeria",   "Gilgamesh"),
    ("aztec",     "Montezuma"),
]

os.makedirs("output", exist_ok=True)

for civ, leader in civs:
    url = BASE_URL + leader.replace(" ", "%20") + ".png"
    print(f"Baixando {leader}...")
    
    response = requests.get(url)
    if response.status_code != 200:
        print(f"  ERRO: {response.status_code} - {url}")
        continue
    
    img = Image.open(BytesIO(response.content)).convert("RGBA")
    img.save(f"output/{civ}.webp", "WEBP", quality=90)
    print(f"  Salvo: output/{civ}.webp")

print("\nConcluído!")