# vibechecker3000
How the Script Works
Page Setup & Styling:
The script starts by configuring Streamlit to run in wide mode with a custom title. It then injects custom CSS to style the entire page with a colorful gradient background, stylized text, and custom borders around the input field.

Welcome Interface:
It creates a friendly AI assistant chat bubble at the top of the screen to greet the user and explain how to use the app, followed by a text input box that captures whatever search term the user types.

Safety Guardrail Check:
Before running any web searches, the script passes the user's input through better-profanity. If any inappropriate words or private parts are detected, it halts the execution immediately and displays an error warning ("This is inappropriate and unreasonable.").

Reddit Web Scraper Function (go_get_reddit_posts):
If the search term is clean, the app triggers a custom scraper. It formats the user's keyword into a URL and sends an HTTP request to Reddit's search feed using a custom User-Agent header so Reddit treats it like a real web browser. It uses BeautifulSoup to parse the XML response and extract the top 15 post titles.

Sentiment Analysis (TextBlob):
The script loops through every retrieved Reddit post title and passes the text to TextBlob. TextBlob calculates a sentiment polarity score between -1.0 and +1.0:

Score > 0.05: Categorized as a positive opinion (W).

Score < -0.05: Categorized as a negative opinion (L).

In-between: Categorized as a neutral opinion (Mid).

Dashboard & Verdict Rendering:
Finally, Streamlit splits the user's screen into three distinct columns and displays the organized post titles inside styled metric boxes. It compares the counts in each category to calculate a final community verdict, triggering a balloon animation if the positive sentiment wins.
