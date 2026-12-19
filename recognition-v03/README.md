# Chart Recognition v0.3
Experimental local OCR for MetaTrader-style dark screenshots. No AI API or broker connection. Extracts header symbol/timeframe and candidate numbers from right price scale; candidates are NOT necessarily the last price. Does not detect candles, structure, or generate trading signals.

## Windows setup
1. Install Python 3.12 and Tesseract OCR (separate application). Ensure tesseract.exe is on PATH, then reopen terminal.
2. Open terminal in recognition-v03 folder.
3. Run:
   py -3.12 -m venv .venv
   .venv\Scripts\python -m pip install -r requirements.txt
   tesseract --version
   .venv\Scripts\python app.py
4. Open http://127.0.0.1:5000 in browser.
5. Upload a screenshot and press Baca screenshot. Verify all fields manually. Try H1, M15, M5 separately.

If Tesseract is not on PATH, add its installation folder to PATH and reopen terminal. Images are temporarily stored locally and removed after processing. Max upload 10 MB. OCR is designed for dark MetaTrader header and right scale; layout changes may require tuning. No live prices, automated analysis or trading. Not yet validated on TEST-001; screenshots are not committed.
