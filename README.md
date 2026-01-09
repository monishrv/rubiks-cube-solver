# 🧩 Rubik's Cube Solver
**Interactive 3D Cube with Python Backend**

![Demo Screenshot](screenshots/demo.jpg)
*3D cube + scramble + timer*

## ✨ Features
- 🎮 **Interactive 3D Rubik's Cube** (drag to rotate)
- 🔀 **Random scrambles** (18-25 official moves)
- ⏱️ **Speedcubing timer** 
- ✅ **Real cube solver** (Kociemba algorithm)
- 🎨 **Standard colors** (WRGYOB)

## 🚀 Quick Start (1 Minute)

### Backend
```bash
pip install fastapi uvicorn kociemba
python main.py
Server: http://127.0.0.1:8000

Frontend
text
Double-click index.html
Play!
text
SCRAMBLE → START TIMER → SOLVE
📱 Controls
Action	Input
Rotate cube	Drag mouse
Zoom	Mouse wheel
New scramble	SCRAMBLE button
Reset cube	SOLVE button
Timer	START/STOP
🛠️ Tech Stack
text
Frontend: Three.js r128 + OrbitControls
Backend: FastAPI + kociemba solver
Colors: Official Rubik's (W=White,R=Red,G=Green...)
📁 Files
text
rubiks-solver/
├── main.py      # API: /get_scramble
├── index.html   # 3D cube + UI
├── README.md    # 📖 This file
└── requirements.txt  # pip install
🐛 Troubleshooting
text
❌ "Connection Failed"
→ Run: python main.py first

❌ "Python Error"  
→ pip install fastapi uvicorn kociemba

❌ No cube visible
→ F12 → Check Console
🎛️ Customize
Change Scramble Length
python
# main.py line ~20
for _ in range(random.randint(15, 30)):  # 15-30 moves
Cube Colors
javascript
// index.html ~line 85
const colors = [0xff0000, 0xffa500, 0xffffff, 0xffff00, 0x00ff00, 0x0000ff];
☁️ Deploy Online (Free)
Backend (Railway)
text
1. railway.app signup
2. git push → Deploy main.py
3. Get URL: https://your-app.up.railway.app
Frontend (Netlify)
text
1. netlify.com/drop
2. Drag index.html
3. Live: https://amazing-cube.netlify.app
📦 requirements.txt
text
fastapi==0.104.1
uvicorn==0.24.0
kociemba==2.4
🤝 Made For
Speedcubers 🥇

Engineering students 🎓

Portfolio projects 💼

Cube teaching 🧑‍🏫

📄 License
MIT - Free to use anywhere!

⭐ Star on GitHub!
Made with ❤️ for cubing enthusiasts

By: [Your Name] | Jan 2026

text

## **Instructions**
1. **VS Code** → `README.md` file
2. **Delete everything** in it
3. **Copy ALL above** (from `# 🧩` to end)
4. **Ctrl+V** → Paste
5. **Ctrl+S** → Save ✅

## **Optional: Add Screenshot**
Run app → Press PrintScreen

Paste in Paint → Save "screenshots/demo.jpg"

Put in folder

text

**🎉 DONE!** Professional README ready! 📋