#!/usr/bin/env python3
"""Fetch transcripts of the curated Apple design talks. Usage: fetch_wwdc_transcripts.py <out-dir>. Edit `groups` to add talks."""
import re,sys,html,os,time,urllib.request
OUT=sys.argv[1]
groups={
"A-principles":["wwdc2026/250","wwdc2025/359","wwdc2018/801","wwdc2018/802","wwdc2017/802","wwdc2021/10126","wwdc2016/805","wwdc2017/816","wwdc2026/227"],
"B-liquid-glass":["wwdc2025/219","wwdc2025/356","wwdc2025/323","wwdc2025/284","wwdc2025/208","wwdc2026/251","wwdc2026/278","wwdc2026/289","wwdc2026/269","meet-with-apple/270"],
"C-motion":["wwdc2018/803","wwdc2018/804","wwdc2024/10145","wwdc2023/10158","wwdc2021/10278","wwdc2023/10258"],
"D-type-symbols-icons":["wwdc2020/10175","wwdc2022/110381","wwdc2017/815","wwdc2019/206","wwdc2025/337","wwdc2025/220","wwdc2025/361","wwdc2019/808"],
"E-navigation-platforms":["wwdc2022/10001","wwdc2024/10147","wwdc2020/10205","wwdc2020/10206","wwdc2026/292","wwdc2020/10104","tech-talks/111456","tech-talks/111466","tech-talks/111463","wwdc2023/10138"],
"F-writing":["wwdc2022/10037","wwdc2024/10140","wwdc2025/404","wwdc2026/290","wwdc2017/813"],
"G-accessibility":["wwdc2025/316","wwdc2020/10020","wwdc2021/10275","wwdc2026/220","wwdc2019/244"],
"H-spatial":["wwdc2023/10072","wwdc2023/10076","wwdc2023/10073","wwdc2024/10086","wwdc2023/10078"],
"I-data-system-ai":["wwdc2022/110340","wwdc2022/110342","wwdc2020/10103","wwdc2023/10194","wwdc2025/281","wwdc2018/806","wwdc2023/10229","wwdc2019/803"],
}
os.makedirs(OUT,exist_ok=True)
for g,ids in groups.items():
    for vid in ids:
        url="https://developer.apple.com/videos/play/%s/"%vid
        try:
            req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
            t=urllib.request.urlopen(req,timeout=40).read().decode("utf-8","replace")
        except Exception as e:
            print("FAIL",vid,e); continue
        title=re.search(r'<title>(.*?)</title>',t,re.S); title=html.unescape(title.group(1)).split(' - ')[0].strip() if title else vid
        desc=re.search(r'<meta name="description" content="([^"]*)"',t); desc=html.unescape(desc.group(1)) if desc else ""
        m=re.search(r'<section id="transcript-content".*?</section>',t,re.S)
        tx=""
        if m:
            seg=re.sub(r'</p>','\n\n',m.group(0))
            tx=html.unescape(re.sub(r'<[^>]+>',' ',seg))
            tx="\n\n".join(re.sub(r'[ \t]+',' ',p).strip() for p in tx.split("\n\n") if p.strip())
        slug=re.sub(r'[^a-z0-9]+','-',title.lower()).strip('-')[:60]
        fn=os.path.join(OUT,"%s__%s__%s.txt"%(g,vid.replace('/','-'),slug))
        with open(fn,"w",encoding="utf-8") as f:
            f.write("# %s\nURL: %s\nSummary: %s\n\n%s\n"%(title,url,desc,tx))
        print("%-22s %-18s %6d words  %s"%(g,vid,len(tx.split()),title[:60]))
        time.sleep(0.4)
