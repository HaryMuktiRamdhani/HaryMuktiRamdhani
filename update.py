#!/usr/bin/env python3
"""Membuat dark_mode.svg dan light_mode.svg untuk README profil. Tanpa library tambahan."""
import calendar, datetime, json, os, re, time, urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

USER = "HaryMuktiRamdhani"

# ===== EDIT DI SINI =====
INFO = [
    ("OS", "Windows 11, Linux, Android"),
    ("Host", "HP 14s-fq1009AU"),
    ("CPU", "AMD Ryzen 3 5300U (4C/8T)"),
    ("Uptime", None),  # otomatis: umur akun GitHub
    ("IDE", "VS Code"),
    None,
    ("Bahasa.Kode", "TypeScript, JavaScript, Python, PHP"),
    ("Bahasa.Web", "HTML, CSS, Markdown"),
    ("Stack", "React, Vite, Tailwind, Laravel"),
    ("Bahasa.Lisan", "Indonesia"),
    None,
    ("Hobi.Software", "Eksperimen AI, Termux, web app"),
]
KONTAK = [("X", "@RyyyFordayyy"), ("Reddit", "u/NotExistensi"), ("LinkedIn", "hary-mukti-53a43437b")]
# ========================

ART = """                        **@%@*                                         
                     *@@%@@%@@%@**                                     
                   *@%@@%@@%@@%@@%@*                                   
                  %@@%@@%@@%@@***%@@%                                  
                *@%@@%@@%@@%@*%*+:*@%@                                 
              *%@@%@@%@@%@@%@@:@:+=:%@*                                
             @@%@@%@@%@@%@@%@@***+=++:*                                
            *@@%@@%@@%@@%@@%@@*:++=++=+                                
           *%@@%@@%@@%@@%@@%*++=++=++=++:                              
           @%@@%@@%@@%@@%@:+=++=++=++=++=+                             
          *@%@@%@@%@@%@@%*++=++=++=++=++=+:                            
          *@%@@%@@%@@%@@%@*+=++=++=++=++=+:                            
           @%@@%@@%*:::::*@%=++=++=++=++=++:                           
           @%@@%@@%:++=++=+*:++=++=++=++=++=:                          
            %@@%@@%*:+=++=++=++=++=++=++=++:                           
            *@@%@@%@@*=++=++=++=++=++=++::                             
              *%@@%@@%@:+=++=++=++=++=+:                               
                *@%@@%@@*=++=++=++=++=+:                               
                    *%@@%*++=++=++=++=+:                               
                       *%@:+=++=++=++=++:                              
                         *:+=++=++=++=++:                              
                          :+=++=++=++=++=                              
                        **++=++=++=++=++=:                             
                      %##*:+=++=++=++=++=+**                           
                   **#-*###*:++=++=++=++=+*##**                        
                **#####**#####*:++=++=++=+*#*####**                    
              *##########*######*:=++=++=:###*#######*                 
            *##*##########*#######*:+=++=*###**########**              
         *###*#############**#######*:++:*%%*#*###########*            
        ###*#################*######**::-&%%****###########            
      *#######################*####*%%&:%&%##**:#########*#*           
     *########################**##*#%%&%%&*##############*##           
    *#######*############*****#***###%&%%&*##############*##*          
    *############*####**%@****########&%%&###############*###          
    *##########*#*#####*##############&%%&###############**##*         
    *###########**####################&%%&################-##*         
    -############**###################&%%&################-###         
    -#############:###################&%%&*###############**##*        
    *#############:##################*&%%&*###############**###        
    *#############:##################*&%%&%######********##*###        
    *#############:##################*&%%&%######*##********###*       
    ##############*##################%&%%&%#########&$&:::&$*###       
    ##############**#################%&%%&%*#####*##&$:=*:=$####*      
    ###############-#################%&%%&%*#####*##&$&&::&:####*      
    ###############-#################%&%%&%*#####*##*$&=$&::*####      
   *###############**###############*%&%%&%%#####*##***::*&**###**     
   *################:###############*%&%%&%%#####*##***&$&*@:-         
   *######**::::::**:###############%%&%%&%%######*##*******:*         """.split("\n")
COL = """                        hhhhhh                                         
                     hhhhhhhhhhhhh                                     
                   hhhhhhhhhhhhhhhhh                                   
                  hhhhhhhhhhhhhhhhhhh                                  
                hhhhhhhhhhhhhhhhsshhhh                                 
              hhhhhhhhhhhhhhhhlhsssshhh                                
             hhhhhhhhhhhhhhhhhhhhsssssh                                
            hhhhhhhhhhhhhhhhhhhssssssss                                
           hhhhhhhhhhhhhhhhhhssssssssssss                              
           hhhhhhhhhhhhhhhssssssssssssssss                             
          hhhhhhhhhhhhhhhhssssssssssssssssl                            
          hhhhhhhhhhhhhhhhhssssssssssssssss                            
           hhhhhhhhhssssshhhssssssssssssssss                           
           hhhhhhhhsssssssshsssssssssssssssss                          
            hhhhhhhhssssssssssssssssssssssss                           
            hhhhhhhhhhsssssssssssssssssssl                             
              hhhhhhhhhsssssssssssssssss                               
                hhhhhhhhhsssssssssssssss                               
                    hhhhhhssssssssssssss                               
                       hhhsssssssssssssss                              
                         hsssssssssssssss                              
                          sssssssssssssss                              
                        wwssssssssssssssss                             
                      twwwssssssssssssssssww                           
                   wwwlwwwwwsssssssssssssswwwww                        
                wwwwwwwwwwwwwwwssssssssssswwwwwwwww                    
              wwwwwwwwwwwwwwwwwwwssssssssswwwwwwwwwwww                 
            wwwwwwwwwwwwwwwwwwwwwwwsssssswwwwwwwwwwwwwwww              
         wwwwwwwwwwwwwwwwwwwwwwwwwwwwsssshttwwwwwwwwwwwwwww            
        wwwwwwwwwwwwwwwwwwwwwwwwwwwwhhllltttwwwwwwwwwwwwwww            
      wwwwwwwwwwwwwwwwwwwwwwwwwwwwwhtttltttwwwwlwwwwwwwwwwww           
     wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwttttttwwwwwwwwwwwwwwwwww           
    wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwtttttwwwwwwwwwwwwwwwwwww          
    wwwwwwwwwwwwwwwwwwwhhhhhhwwwwwwwwwttttwwwwwwwwwwwwwwwwwww          
    wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwttttwwwwwwwwwwwwwwwwwwww         
    wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwttttwwwwwwwwwwwwwwwwlwww         
    lwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwttttwwwwwwwwwwwwwwwwlwww         
    lwwwwwwwwwwwwwlwwwwwwwwwwwwwwwwwwwttttwwwwwwwwwwwwwwwwwwwww        
    wwwwwwwwwwwwwwlwwwwwwwwwwwwwwwwwwwttttwwwwwwwwwwwwwwwwwwwww        
    wwwwwwwwwwwwwwlwwwwwwwwwwwwwwwwwwwtttttwwwwwwwwwwwwwwwwwwww        
    wwwwwwwwwwwwwwlwwwwwwwwwwwwwwwwwwwtttttwwwwwwwwwwwwwwwwwwwww       
    wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwttttttwwwwwwwwwooosssoowwww       
    wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwttttttwwwwwwwwwoosswssowwwww      
    wwwwwwwwwwwwwwwlwwwwwwwwwwwwwwwwwttttttwwwwwwwwwoooossolwwwww      
    wwwwwwwwwwwwwwwlwwwwwwwwwwwwwwwwwttttttwwwwwwwwwwoosooslwwwww      
   wwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwwtttttttwwwwwwwwwhhsswohwwwwww     
   wwwwwwwwwwwwwwwwwlwwwwwwwwwwwwwwwwtttttttwwwwwwwwwhhooohhsl         
   wwwwwwwwwssssslwwlwwwwwwwwwwwwwwwttttttttwwwwwwwwwwwwwwwwsw         """.split("\n")

THEMES = {
    "dark_mode.svg": dict(bg="#0b1120", line="#1e293b", text="#cbd5e1", dim="#475569", key="#7fb89c",
        val="#93c5fd", add="#4ade80", rem="#f87171",
        h="#7c8ba5", s="#e0b896", w="#e2e8f0", t="#5f86b0", o="#d99152", l="#8795a8"),
    "light_mode.svg": dict(bg="#f8fafc", line="#cbd5e1", text="#1e293b", dim="#94a3b8", key="#3f6b56",
        val="#1d4ed8", add="#15803d", rem="#b91c1c",
        h="#0f172a", s="#a9714b", w="#64748b", t="#1e4e79", o="#b45309", l="#475569"),
}
WIDTH = 56  # lebar panel info (karakter)


def api(path):
    head = {"Accept": "application/vnd.github+json", "User-Agent": USER}
    if os.getenv("GH_TOKEN"):
        head["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    req = urllib.request.Request("https://api.github.com" + path, headers=head)
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read()
        return r.status, json.loads(body) if body else None


def ambil_statistik(s):
    """Memperbarui s. Bagian yang gagal tetap memakai angka lama."""
    repos = []
    try:
        u = api(f"/users/{USER}")[1]
        s.update(repo=u["public_repos"], follower=u["followers"])
        page = 1
        while True:
            batch = api(f"/users/{USER}/repos?type=owner&per_page=100&page={page}")[1]
            repos += batch
            if len(batch) < 100:
                break
            page += 1
        s["bintang"] = sum(r["stargazers_count"] for r in repos)
    except Exception as e:
        print("Gagal ambil profil/repo:", e)
    try:
        s["commit"] = api(f"/search/commits?q=author:{USER}&per_page=1")[1]["total_count"]
    except Exception as e:
        print("Gagal ambil commit:", e)

    pending = [r["name"] for r in repos if not r["fork"]]
    if not pending:
        return s
    add = rem = 0
    for _ in range(8):  # GitHub butuh waktu menghitung (HTTP 202)
        sisa = []
        for name in pending:
            try:
                status, data = api(f"/repos/{USER}/{name}/stats/contributors")
            except Exception as e:
                print(name, e)
                sisa.append(name)
                continue
            if status == 202:
                sisa.append(name)
                continue
            for c in data or []:
                if (c.get("author") or {}).get("login", "").lower() == USER.lower():
                    add += sum(w["a"] for w in c["weeks"])
                    rem += sum(w["d"] for w in c["weeks"])
        pending = sisa
        if not pending:
            s.update(add=add, rem=rem)
            break
        time.sleep(8)
    else:
        print("Baris kode belum siap untuk:", pending)
    return s


def umur_akun(mulai=datetime.date(2025, 1, 23)):
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).date()  # WIB
    months = (now.year - mulai.year) * 12 + now.month - mulai.month - (now.day < mulai.day)
    y, m = divmod(mulai.month - 1 + months, 12)
    y += mulai.year
    anchor = datetime.date(y, m + 1, min(mulai.day, calendar.monthrange(y, m + 1)[1]))
    return f"{months // 12} tahun, {months % 12} bulan, {(now - anchor).days} hari"


def num(s, k):
    return "..." if s.get(k) is None else f"{s[k]:,}".replace(",", ".")


def field(key, val, width, vcls="val"):
    dots = "." * max(2, width - len(key) - len(val) - 5)
    return [(". ", "dim"), (key, "key"), (": ", "text"), (dots + " ", "dim"), (val, vcls)]


def judul(t):
    return [(t + " ", "text"), ("─" * (WIDTH - len(t) - 1), "dim")]


def panel(s):
    rows = [judul("hary@github")]
    for item in INFO:
        rows.append(field(item[0], item[1] or umur_akun(), WIDTH) if item else [(".", "dim")])
    rows += [[], judul("- Kontak")] + [field(k, v, WIDTH) for k, v in KONTAK]
    rows += [[], judul("- Statistik GitHub")]
    sep = [(" | ", "dim")]
    rows.append(field("Repo", num(s, "repo"), 28) + sep + field("Bintang", num(s, "bintang"), 25)[1:])
    rows.append(field("Commit", num(s, "commit"), 28) + sep + field("Follower", num(s, "follower"), 25)[1:])
    if s.get("add") is None:
        rows.append(field("Baris.Kode", "...", WIDTH))
    else:
        net = f"{s['add'] - s['rem']:,}".replace(",", ".")
        plus, minus = num(s, "add") + "++", num(s, "rem") + "--"
        r = field("Baris.Kode", f"{net} ( {plus}, {minus} )", WIDTH)[:-1]
        rows.append(r + [(net + " ( ", "val"), (plus, "add"), (", ", "text"), (minus, "rem"), (" )", "val")])
    return rows


def render(s, c):
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="990" height="520" viewBox="0 0 990 520" '
           'role="img" aria-label="Profil GitHub Hary Mukti Ramdhani">',
           f"<!--stats:{json.dumps(s)}-->",
           "<style>text{font-family:ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',Menlo,monospace;"
           "white-space:pre}</style>",
           f'<rect x=".5" y=".5" width="989" height="519" rx="12" fill="{c["bg"]}" stroke="{c["line"]}"/>']

    def teks(x, y, t, cls, cw, size):
        out.append(f'<text xml:space="preserve" x="{x}" y="{y}" font-size="{size}" fill="{c[cls]}" '
                   f'textLength="{len(t) * cw:g}" lengthAdjust="spacingAndGlyphs">{escape(t)}</text>')

    for y, (row, col) in enumerate(zip(ART, COL)):
        for m in re.finditer(r"([hswtol])\1*", col):
            teks(18 + m.start() * 6, 28 + y * 10, row[m.start():m.end()], m[1], 6, 10)
    for i, row in enumerate(panel(s)):
        x = 466
        for t, cls in row:
            teks(x, 38 + i * 20, t, cls, 9, 15)
            x += len(t) * 9
    out.append("</svg>")
    return "\n".join(out)


def tulis(s):
    for name, theme in THEMES.items():
        Path(name).write_text(render(s, theme), encoding="utf-8")


if __name__ == "__main__":
    lama = {}
    if Path("dark_mode.svg").exists():
        m = re.search(r"<!--stats:(.*?)-->", Path("dark_mode.svg").read_text(encoding="utf-8"))
        lama = json.loads(m[1]) if m else {}
    tulis(ambil_statistik(lama))
