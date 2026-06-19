# 🐍 Python Portfolio — Chrisantus Ebube Madueke"BigMario

Hello! Welcome to my little Python playground.  
These scripts started as exercises, but they turned out pretty neat—so I decided to collect them here.  
No fancy libraries, no imports, just vanilla Python solving real‑worldish puzzles in a few lines.

If you’re learning Python (or just like seeing how much you can pull off with the bare basics), you’ll probably find something useful here.

---

## 📜 What’s Inside

| # | Script | Quick Description | Concepts I Messed With |
|---|--------|-------------------|--------------------------|
| 1 | **Your Name, Your Cipher** | Takes a full name and shifts every letter forward by the length of the first name. Wraps Z back to A, and I included a simple decrypt function to reverse it. | Strings, `ord`/`chr`, modulo wrapping, functions |
| 2 | **Birthday Countdown Machine** | Store your birth date as a tuple. It tells you how many days you’ve been alive, the weekday you were born (using Zeller’s formula by hand), and how many days ’til your next birthday. No `datetime` cheating. | Tuples, manual date math, Zeller’s congruence, conditions |
| 8 | **The Vowel DNA Test** | Mash up your name, your mom’s name, and the street you grew up on into one big string. It spits out stats: total characters (no spaces), unique letters, vowel percentage, most repeated letter, and whether it has all five vowels. | Sets, counters, string chops, percentages |
| 9 | **Movie Night Negotiator** | Three friends each list 8 Nollywood films they actually wanna watch. Convert to sets, then find: unanimous picks, movies only one person wants, films exactly two people are down for (and who those two are), and the best compromise pick everyone can agree on. | Sets, intersections, set differences, dictionaries, sorting |

Everything is self‑contained—just copy, paste, and run.

---

## 🚀 How to Run

```bash
# Grab the repo
git clone <repo-url>
cd python-portfolio

# Fire up any script
python question1.py
python question2.py
python question8.py
python question9.py
