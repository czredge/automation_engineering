"""How long will it take to say? python script_time.py <file.md> [words per minute]"""
import re, sys
text = open(sys.argv[1]).read(); wpm = int(sys.argv[2]) if len(sys.argv) > 2 else 140
spoken = " ".join(re.findall(r'"([^"]+)"', text))           # only what's said out loud, in quotes
n = len(spoken.split()); secs = n / wpm * 60
print(f"{n} spoken words, about {int(secs // 60)}:{int(secs % 60):02d} at {wpm} words a minute, plus the clicks")
