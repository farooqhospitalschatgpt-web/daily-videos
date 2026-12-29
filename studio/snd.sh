# sh snd.sh ep06.py : makes tl.json and mix.wav without needing the pictures
python3 -c "
import sys;sys.argv=['x','build'];s=open('$1').read();s=s[:s.index('YE=(')];exec(s);print([round(q,2) for q in ST])" && python3 mix.py x
