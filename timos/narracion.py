"""Narra un guion de episodios/ para escucharlo antes de animarlo.

Uso: KOKORO_DIR=/ruta python narracion.py episodios/01-torre-eiffel.md salida.mp4
"""
import hashlib, os, re, subprocess, sys, tempfile
from multiprocessing import Pool
import numpy as np
import sonido
from pixel import *
import marca

FONETICA = {"Lustig": "Lústig", "Victor": "Víctor", "Eiffel": "Eifel", "Poisson": "Puasón", "poisson": "puasón", "Hostinné": "Jóstiñe",
            "Times Square": "Táim Skuér", "Pittsburgh": "Pítsburg", "sheriff": "chérif", "1889": "mil ochocientos ochenta y nueve",
            "1910": "mil novecientos diez", "1925": "mil novecientos veinticinco", "1929": "mil novecientos veintinueve",
            "1935": "mil novecientos treinta y cinco", "1947": "mil novecientos cuarenta y siete", "1961": "mil novecientos sesenta y uno",
            "1820": "mil ochocientos veinte", "1821": "mil ochocientos veintiuno", "1822": "mil ochocientos veintidós", "1823": "mil ochocientos veintitrés",
            "1826": "mil ochocientos veintiséis", "1845": "mil ochocientos cuarenta y cinco", "2020": "dos mil veinte",
            "MacGregor": "Magrégor", "Poyais": "Poyáis", "Gregor": "Grégor", "George Frederic": "Yorch Fréderic", "Glasgow": "Glásgou", "James Hastie": "Yeims Jeisti", "Hastie": "Jeisti",
            "Damian Clavel": "Damián Clavel", "Ponzi": "Pontsi",
            "1869": "mil ochocientos sesenta y nueve", "1873": "mil ochocientos setenta y tres", "1876": "mil ochocientos setenta y seis", "1878": "mil ochocientos setenta y ocho",
            "1881": "mil ochocientos ochenta y uno", "Spitzeder": "Espítseder", "Adele": "Adéle", "Múnich": "Múnik", "Auteuil": "Otéi", "madame": "madám",
            "1937": "mil novecientos treinta y siete", "1940": "mil novecientos cuarenta", "1943": "mil novecientos cuarenta y tres", "1944": "mil novecientos cuarenta y cuatro",
            "1945": "mil novecientos cuarenta y cinco", "1949": "mil novecientos cuarenta y nueve", "1951": "mil novecientos cincuenta y uno",
            "Han van Meegeren": "Jan Van Méjeren", "Van Meegeren": "Van Méjeren", "Vermeer": "Vermér", "Göring": "Guéring", "Hermann": "Jérman", "Hitler": "Jítler", "Juliana": "Yuliána",
            "Bredius": "Brédius", "Pieter de Hooch": "Píter de Jój", "Alois Miedl": "Álois Mídel", "Miedl": "Mídel", "Joop Piller": "Yóp Píler", "Jacques Goudstikker": "Yák Jáutstiker",
            "Goudstikker": "Jáutstiker", "Führer": "Fiúrer", "Jonathan Lopez": "Yónatan López", "pizza": "pitsa",
            "1896": "mil ochocientos noventa y seis", "1924": "mil novecientos veinticuatro", "1926": "mil novecientos veintiséis", "1930": "mil novecientos treinta",
            "1932": "mil novecientos treinta y dos", "1955": "mil novecientos cincuenta y cinco", "Waterlow": "Uóterlou", "sir William": "ser Uíliam", "Sir William": "Ser Uíliam",
            "Marang": "Maráng", "Karel": "Kárel", "Adolph Hennies": "Ádolf Jénis", "Hennies": "Jénis", "Bandeira": "Bandéira", "Pereira": "Peréira", "Junior": "Yúnior", "Campos e Sá": "Campos i Sá",
            "Smith": "Esmiz", "Cooper": "Cúper", "Jones": "Yóuns",
            "1856": "mil ochocientos cincuenta y seis", "1898": "mil ochocientos noventa y ocho", "1902": "mil novecientos dos", "1903": "mil novecientos tres",
            "1906": "mil novecientos seis", "1918": "mil novecientos dieciocho", "1302": "mil trescientos dos", "1202": "mil doscientos dos",
            "Thérèse": "Terés", "Humbert": "Umbér", "Frédéric": "Frederík", "Crawford": "Cróford", "Toulouse": "Tulús", "Parmentier": "Parmantié", "Duret": "Diuré",
            "Waldeck-Rousseau": "Valdék Rusó", "Regnier": "Reñié", "Le Matin": "Le Matán", "Broadway": "Bróduei", "Morgan": "Mórgan",
            "1908": "mil novecientos ocho", "1922": "mil novecientos veintidós", "Köpenick": "Képenik", "Wilhelm": "Víljelm", "Voigt": "Fókt", "Langerhans": "Lánguerjans", "Wismar": "Vísmar",
            "1857": "mil ochocientos cincuenta y siete", "1890": "mil ochocientos noventa", "1897": "mil ochocientos noventa y siete", "1904": "mil novecientos cuatro",
            "1905": "mil novecientos cinco", "1907": "mil novecientos siete", "1916": "mil novecientos dieciséis",
            "Cassie": "Kássi", "Chadwick": "Chádwik", "Elizabeth": "Elísabez", "Bigley": "Bígli", "Andrew": "Ándru", "Carnegie": "Cárnegui", "Cleveland": "Clívland", "Ohio": "Ojáio",
            "De Vere": "De Vir", "Leroy": "Lerói", "Iri": "Íri", "Reynolds": "Réinolds", "Oberlin": "Óuberlin", "Charles Beckwith": "Charls Békuiz", "Beckwith": "Békuiz",
            "Newton": "Niúton", "Buckeye Fish Company": "Bákai Fish Cómpani",
            "1871": "mil ochocientos setenta y uno", "1872": "mil ochocientos setenta y dos", "George Roberts": "Yorch Róberts", "Roberts": "Róberts", "William": "Uíliam", "Ralston": "Rólston",
            "Philip Arnold": "Fílip Árnold", "Arnold": "Árnold", "John": "Yon", "Slack": "Eslák", "Kentucky": "Kentáki", "Leopold Keller": "Léopold Kéler", "Asbury Harpending": "Ásberi Jarpénding", "Harpending": "Jarpénding",
            "Tiffany": "Tífani", "Henry Janin": "Jénri Yánin", "Janin": "Yánin", "Wyoming": "Uayóming", "Rothschild": "Rótschild", "Clarence": "Clárens", "King": "King", "Colton": "Cólton", "whisky": "uíski",
            "Ada Copeland": "Éida Cóupland", "James Todd": "Yéims Tod",
            "1797": "mil setecientos noventa y siete", "1893": "mil ochocientos noventa y tres", "1895": "mil ochocientos noventa y cinco", "1899": "mil ochocientos noventa y nueve", "1913": "mil novecientos trece",
            "1914": "mil novecientos catorce", "1920": "mil novecientos veinte", "1923": "mil novecientos veintitrés", "2012": "dos mil doce", "Mary": "Méri", "Bicêtre": "Bisétr", "Vidocq": "Vidók", "Rodolphe Reiss": "Rodólf Ráis", "Reiss": "Ráis",
            "Tranchard": "Tranchár", "Elliot": "Éliot", "Microsoft": "Máicrosoft", "No hay niña": "No hay niñia",
            "1919": "mil novecientos diecinueve", "1934": "mil novecientos treinta y cuatro", "Charles.": "Charls.", "Rose": "Róus", "Benjamin Brown": "Benjamín Bráun", "Benjamin": "Benjamín", "Hanover": "Jánover",
            "Patrick Horan": "Pátrik Jóran", "Horan": "Jóran", "Boston Post": "Bóston Póust", "Miller": "Míler", "McMasters": "Makmásters", "Pulitzer": "Púlitser", "Houston": "Jiúston", "Brooklyn": "Brúklin",
            "Sic vos non vobis": "Sik vos non vobis",
            "1880": "mil ochocientos ochenta", "1883": "mil ochocientos ochenta y tres", "1885": "mil ochocientos ochenta y cinco", "1900": "mil novecientos", "1901": "mil novecientos uno", "1911": "mil novecientos once", "1928": "mil novecientos veintiocho",
            "George Parker": "Yorch Párker", "Parker": "Párker", "William McCloundy": "Uíliam Makláundi", "McCloundy": "Makláundi", "O'Brien": "Obráien", "Wikipedia": "Uikipédia", "New York World": "Niu York Uórld",
            "Peter Jensen Brown": "Píter Yénsen Bráun", "Brown": "Bráun", "Luigi Corelli": "Luíyi Coréli", "Corelli": "Coréli", "Central Park": "Céntral Park", "Edward Basso": "Éduar Báso", "Basso": "Báso", "Ellis Island": "Élis Áiland",
            "Karl Hoopes": "Karl Júps", "Boston Globe": "Bóston Glóub", "Mae West": "Méi Uést", "Lloyd Haigh": "Lóid Jéig", "Haigh": "Jéig", "Washington Roebling": "Uáshinton Róublin", "Sing Sing": "Sin Sin",
            "Richard Haw": "Ríchar Jo", "Drake": "Dréik",
            "1596": "mil quinientos noventa y seis", "1915": "mil novecientos quince", "1931": "mil novecientos treinta y uno", "1933": "mil novecientos treinta y tres", "1936": "mil novecientos treinta y seis", "1939": "mil novecientos treinta y nueve", "Oscar Hartzell": "Óscar Jártsel", "Hartzell": "Jártsel", "Sudie": "Súdi", "Iowa": "Áioua", "Minnesota": "Minesóta", "Adrian": "Éidrian", "Zachman": "Sákman", "John Maynard Keynes": "Yon Méinar Kéins", "Keynes": "Kéins", "Sioux City": "Su Síti", "Charlie Jones": "Chárli Yóuns", "Buckland": "Bákland", "Devon": "Dévon", "Abraham Lincoln": "Ábraham Línkoln", "Sir Francis": "Ser Fránsis", "Francis": "Fránsis"}


def trozos(md, tope=110):
    """[(parte, texto, pausa, habla)] a partir de las líneas '>' del guion. habla = frase dicha por un personaje."""
    out = []; parte = ""
    for l in md.splitlines():
        if l.startswith("## "): parte = re.sub(r"^\d+\. ", "", l[3:])
        if not l.startswith("> "): continue
        fr = re.split(r"(?<=[.?!…»])\s+(?=[A-ZÁÉÍÓÚ¿¡«])", l[2:].strip()); g = [fr[0]]
        for f in fr[1:]:
            if len(g[-1]) + len(f) < tope and not l.startswith("> «"): g[-1] += " " + f
            else: g.append(f)
        out += [[parte, t, .28, l.startswith("> «")] for t in g]; out[-1][2] = .6
    for a, b in zip(out, out[1:]):
        if a[0] != b[0]: a[2] = 1.3
    return out


def fon(t):
    f = re.sub("|".join(map(re.escape, FONETICA)), lambda m: FONETICA[m[0]], t)
    return re.sub(r"[«»]", "", f).replace("…", ",")


def di(a):
    n, t, habla = a
    if habla and t[0] != "«": t = "«" + t          # el personaje conserva su voz en todas las frases de la cita
    f = fon(t).strip(" ,")
    voz = os.environ.get("VOZ", "em_santa"); d = os.path.join(os.environ.get("TIMOS_TMP", tempfile.gettempdir()), "voz"); os.makedirs(d, exist_ok=True)
    c = f"{d}/{hashlib.md5(f'{voz}|{t[:1]}|{f}'.encode()).hexdigest()}.npy"      # solo se vuelve a narrar lo que cambia
    if not os.path.exists(c): np.save(c, sonido.voces([(n, t, f, 0)], os.environ["KOKORO_DIR"], voz)[n])
    return np.load(c)


def un_nucleo(): os.sched_setaffinity(0, {(os.getpid()) % os.cpu_count()})


def lineas(t, tope=350):
    out = [""]
    for w in t.split():
        if ancho((out[-1] + " " + w).strip()) > tope: out.append("")
        out[-1] = (out[-1] + " " + w).strip()
    return out


def cuadro(fondo, parte, t):
    im = fondo.copy(); d = lapiz(im); d.rectangle((0, 150, 384, 216), fill=C["ink"]); d.line((0, 150, 384, 150), fill=C["gold"])
    d.text((14, 157), parte.upper().translate(str.maketrans("ÁÉÍÓÚ", "AEIOU")), font=fuente(8), fill=C["gold"])
    for k, l in enumerate(lineas(t)): d.text((14, 173 + 13 * k), l, font=fuente(8), fill=C["cream"])
    return im.convert("RGB").resize((1280, 720), Image.NEAREST)


if __name__ == "__main__":
    T = trozos(open(sys.argv[1]).read())
    with Pool(os.cpu_count(), un_nucleo) as p: V = p.map(di, [(n, x[1], x[3]) for n, x in enumerate(T)], chunksize=1)
    tmp = tempfile.mkdtemp(); fondo = marca.cabecera().crop((90, 72, 474, 288)); pistas = []; lista = ""; seg = 0
    for n, ((parte, t, pausa, _), v) in enumerate(zip(T, V)):
        x = np.concatenate([v, np.zeros(int(pausa * sonido.SR), np.float32)])
        q = round((seg + len(x) / sonido.SR) * 24) - round(seg * 24); seg += len(x) / sonido.SR; pistas.append(x)
        cuadro(fondo, parte, t).save(f"{tmp}/{n:03}.png"); lista += f"file '{tmp}/{n:03}.png'\nduration {q / 24:.5f}\n"
    open(f"{tmp}/l.txt", "w").write(lista + f"file '{tmp}/{len(T) - 1:03}.png'\n")
    np.concatenate(pistas).astype("<f4").tofile(f"{tmp}/a.f32")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{tmp}/l.txt", "-f", "f32le", "-ar", str(sonido.SR), "-ac", "1", "-i", f"{tmp}/a.f32",
                    "-r", "24", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-af", "loudnorm=I=-15:TP=-2", "-ar", "48000", "-c:a", "aac", "-b:a", "128k",
                    "-t", f"{seg:.3f}", "-movflags", "+faststart", sys.argv[2]], check=True)
    print(f"{len(T)} frases, {int(seg // 60)}:{int(seg % 60):02}, máx. líneas {max(len(lineas(t)) for _, t, _, _ in T)}")
