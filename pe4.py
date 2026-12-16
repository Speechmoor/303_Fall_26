# Pair Exercise #4 - Concurrency
# Partners: Bobby Cruz

import re
import time
from concurrent.futures import ThreadPoolExecutor

import wikipedia


def safe_filename(title):
    """Replace characters that are not allowed in file names (e.g. / or :)."""
    return re.sub(r'[\\/:*?"<>|]', "-", title) + ".txt"


# ---------------------------------------------------------------
# Section A: sequentially download wikipedia content
# ---------------------------------------------------------------

# A1. Get a list of related topics
topics = wikipedia.search("generative artificial intelligence")

# A2. Download each page and save its references, one topic at a time
start = time.perf_counter()

for topic in topics:
    try:
        page = wikipedia.page(topic, auto_suggest=False)
        title = page.title
        references = page.references  # a list of URL strings
    except (wikipedia.exceptions.WikipediaException, KeyError) as error:
        # e.g. a disambiguation page, or a page with no references
        print(f"Skipped {topic}: {type(error).__name__}")
        continue

    # .write() needs a string, so join the list with newlines
    with open(safe_filename(title), "w", encoding="utf-8") as file:
        file.write("\n".join(references))

# A3. Report the time taken for all topics
sequential_time = time.perf_counter() - start
print(f"Sequential download took {sequential_time:.2f} seconds")


# ---------------------------------------------------------------
# Section B: concurrently download wikipedia content
# ---------------------------------------------------------------

# B1. Get a list of related topics
topics = wikipedia.search("generative artificial intelligence")


# B2. Function that downloads and saves the references for one topic
def wiki_dl_and_save(topic):
    """Save the references of a topic's wikipedia page to <title>.txt."""
    try:
        page = wikipedia.page(topic, auto_suggest=False)
        title = page.title
        references = page.references
    except (wikipedia.exceptions.WikipediaException, KeyError) as error:
        print(f"Skipped {topic}: {type(error).__name__}")
        return

    with open(safe_filename(title), "w", encoding="utf-8") as file:
        file.write("\n".join(references))


# B3. Run the function on every topic using a pool of threads
start = time.perf_counter()

with ThreadPoolExecutor() as executor:
    # list() makes any error raised inside a thread show up here
    list(executor.map(wiki_dl_and_save, topics))

# B4. Report the time taken for all topics
concurrent_time = time.perf_counter() - start
print(f"Concurrent download took {concurrent_time:.2f} seconds")