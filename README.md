# vibechecker3000

An interactive Streamlit app that performs real-time sentiment analysis on Reddit discussions to give you an automated "vibe check."

---

## 🛠️ How the Code Works

* **Page Setup & Styling:** Configures Streamlit in wide mode and injects custom CSS for a gradient background, Comic Sans font, and custom borders.
* **Welcome Interface:** Displays a friendly assistant chat bubble to introduce the tool.
* **Safety Guardrail Check:** Uses `better-profanity` to scan inputs. If inappropriate content is detected, execution stops with a warning: *"This is inappropriate and unreasonable."*
* **Reddit Web Scraper (`go_get_reddit_posts`):** Converts search terms into a search RSS query, uses custom browser headers, and parses the XML feed with `BeautifulSoup` to pull the top 15 post titles.
* **Sentiment Analysis (`TextBlob`):** Evaluates every title's polarity score:
  * **Score > 0.05:** Positive (Huge W)
  * **Score < -0.05:** Negative (Massive L)
  * **In-between:** Neutral (Pure Mid)
* **Dashboard & Verdict Rendering:** Renders 3 columns for organized feedback and presents a final community verdict with balloon animations for top vibes.
