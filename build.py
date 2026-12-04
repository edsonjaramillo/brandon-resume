import html, re, subprocess


def esc(s):
    return html.escape(s)


CSS = """@page{size:Letter;margin:0.4in 0.55in}
body{font-family:Georgia,'Times New Roman',serif;font-size:9.5pt;line-height:1.25;color:#222;margin:0}
h1{font-size:24pt;margin:0;letter-spacing:2px;text-align:center;color:#1f3a5f}
.contact{text-align:center;font-size:10pt;margin:2px 0 8px;color:#444}
.tag{text-align:center;font-weight:bold;letter-spacing:1px;font-size:10.5pt;margin:6px 0 4px}
h2{font-size:10.5pt;letter-spacing:1.5px;color:#1f3a5f;border-bottom:1.5px solid #1f3a5f;margin:8px 0 4px;padding-bottom:1px}
.job{display:flex;justify-content:space-between;margin-top:4px;break-after:avoid}
.job b{font-size:10pt}.dates{font-style:italic}
ul{margin:3px 0 0;padding-left:18px}li{margin-bottom:2px}p{margin:4px 0}
.cl p{margin:0 0 9px;font-size:11pt;line-height:1.45}.cl .contact{margin-bottom:18px}
"""


def page(body, title):
    open(title + ".html", "w").write(
        f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>"
    )
    subprocess.run(
        [
            "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
            "--headless",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={title}.pdf",
            f"file://{__import__('os').getcwd()}/{title}.html",
        ],
        check=True,
        capture_output=True,
    )


# Resume
L = open("Resume_Brandon_Jaramillo.txt").read().replace("an:wd", "and").split("\n")
out = [
    f"<h1>{esc(L[0])}</h1><div class=contact>{esc(L[1])}</div><div class=tag>{esc(L[3])}</div>"
]
i = 4
ul = False
para = []


def flush():
    global para
    if para:
        out.append("<p>" + esc(" ".join(para)) + "</p>")
        para = []


while i < len(L):
    l = L[i]
    i += 1
    if l.startswith("- "):
        flush()
        if not ul:
            out.append("<ul>")
            ul = True
        t = l[2:]
        while i < len(L) and L[i].startswith("  "):
            t += " " + L[i].strip()
            i += 1
        if (
            ":" in t
            and L[i - 1]
            and not t.startswith(
                (
                    "Coordinated",
                    "Trained",
                    "Covered",
                    "Tracked",
                    "Gave",
                    "Kept",
                    "Relayed",
                    "Served",
                    "Built",
                    "Was",
                    "Processed",
                    "Entered",
                    "Handled",
                    "Organized",
                    "Helped",
                    "Communicated",
                )
            )
        ):
            a, b = t.split(":", 1)
            out.append(f"<li><b>{esc(a)}:</b>{esc(b)}</li>")
        else:
            out.append(f"<li>{esc(t)}</li>")
        continue
    if ul:
        out.append("</ul>")
        ul = False
    if not l.strip():
        flush()
        continue
    if l.isupper():
        flush()
        out.append(f"<h2>{esc(l)}</h2>")
        continue
    if (
        "|" in l
        and i < len(L)
        and ("20" in L[i])
        and " | " in L[i]
        and not L[i].startswith("-")
    ):
        flush()
        c, loc = [x.strip() for x in l.split("|")]
        r, d = [x.strip() for x in L[i].rsplit("|", 1)]
        i += 1
        out.append(
            f"<div class=job><span><b>{esc(c)}</b> | {esc(loc)}</span><span></span></div><div class=job><span><i>{esc(r)}</i></span><span class=dates>{esc(d)}</span></div>"
        )
        continue
    if "|" in l and l.startswith(("Guntersville High")):
        flush()
        out.append(
            f"<div class=job><b>{esc(l.split('|')[0].strip())}</b><span>{esc(l.split('|')[1].strip())}</span></div>"
        )
        continue
    if l.startswith("High School"):
        a, b = [x.strip() for x in l.split("|")]
        out.append(
            f"<div class=job><i>{esc(a)}</i><span class=dates>{esc(b)}</span></div>"
        )
        continue
    para.append(l.strip())
flush()
if ul:
    out.append("</ul>")
page("".join(out), "Resume_Brandon_Jaramillo")
# Cover
C = (
    open("Cover_Letter_Brandon_Jaramillo.txt")
    .read()
    .replace("[Date]", "December 4, 2026")
    .split("\n")
)
o = [f"<h1 style='font-size:20pt'>{esc(C[0])}</h1><div class=contact>{esc(C[1])}</div>"]
for blk in "\n".join(C[2:]).strip().split("\n\n"):
    t = esc(" ".join(blk.split("\n")) if "Kay Miller" not in blk else "").strip()
    if "Kay Miller" in blk:
        t = "<br>".join(esc(x) for x in blk.split("\n"))
    else:
        m = re.match(
            r"^((?:Bilingual support and translation|Onboarding and coordination|Confidential records and accuracy|Being accessible on the floor)\.)(.*)",
            t,
        )
        if m:
            t = f"<b>{m.group(1)}</b>{m.group(2)}"
    if blk.startswith("Sincerely"):
        t = "Sincerely,"
    o.append(f"<p>{t}</p>")
page("<div class=cl>" + "".join(o) + "</div>", "Cover_Letter_Brandon_Jaramillo")
